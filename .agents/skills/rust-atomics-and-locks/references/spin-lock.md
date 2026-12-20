# Спин-блокировка и безопасный интерфейс

Спин-блокировка многократно пытается захватить атомарный флаг и не усыпляет ожидающий поток. Используй этот разбор для аудита собственной блокировки. Для кода приложения сначала оцени [стандартный Mutex](std-locks.md). Активное ожидание потребляет процессорное время и может мешать владельцу освободить ресурс.

## Докажи два разных свойства

1. **Исключительность.** Единственная успешная замена `false → true` создаёт один guard. Пока он существует, новый захват невозможен. Получить guard напрямую, скопировать его или освободить замок через посторонний вызов нельзя.
2. **Видимость.** Все обращения через прежний guard предшествуют `store(false, Release)`. Следующий успешный CAS читает это `false` с `Acquire`, прежде чем новый владелец обращается к данным. При первом захвате исходное значение должно быть безопасно передано потоку, например через `thread::scope`.

Одной исключительности на уровне флага с `Relaxed` недостаточно для обычного содержимого `UnsafeCell`. См. [порядок памяти](ordering.md).

## Минимальный учебный пример

Приватные поля и небезопасные операции изолированы в модуле. `try_lock` делает одну сильную попытку. `lock` после отказа сначала опрашивает флаг чтением, чтобы реже оспаривать кеш-линию.

```rust
mod spin {
    use std::cell::UnsafeCell;
    use std::marker::PhantomData;
    use std::ops::{Deref, DerefMut};
    use std::sync::atomic::{
        AtomicBool,
        Ordering::{Acquire, Relaxed, Release},
    };

    pub struct Spin<T> {
        busy: AtomicBool,
        value: UnsafeCell<T>,
    }

    // SAFETY: только владелец guard получает доступ к T.
    // Между владельцами T может переходить в другой поток.
    unsafe impl<T: Send> Sync for Spin<T> {}

    #[must_use]
    pub struct Guard<'a, T> {
        lock: &'a Spin<T>,
        access: PhantomData<&'a mut T>,
    }

    impl<T> Spin<T> {
        pub fn new(value: T) -> Self {
            Self {
                busy: AtomicBool::new(false),
                value: UnsafeCell::new(value),
            }
        }

        pub fn try_lock(&self) -> Option<Guard<'_, T>> {
            self.busy
                .compare_exchange(false, true, Acquire, Relaxed)
                .ok()?;
            Some(Guard {
                lock: self,
                access: PhantomData,
            })
        }

        pub fn lock(&self) -> Guard<'_, T> {
            loop {
                if let Some(guard) = self.try_lock() {
                    return guard;
                }
                while self.busy.load(Relaxed) {
                    std::hint::spin_loop();
                }
            }
        }
    }

    impl<T> Deref for Guard<'_, T> {
        type Target = T;
        fn deref(&self) -> &T {
            // SAFETY: живой guard исключает другого владельца.
            // Общая ссылка заимствует guard и мешает получить &mut Guard.
            unsafe { &*self.lock.value.get() }
        }
    }

    impl<T> DerefMut for Guard<'_, T> {
        fn deref_mut(&mut self) -> &mut T {
            // SAFETY: guard единственный, а его заимствование эксклюзивно.
            unsafe { &mut *self.lock.value.get() }
        }
    }

    impl<T> Drop for Guard<'_, T> {
        fn drop(&mut self) {
            self.lock.busy.store(false, Release);
        }
    }
}

#[test]
fn one_guard_and_two_writers() {
    let data = spin::Spin::new(0);
    let first = data.lock();
    assert!(data.try_lock().is_none());
    drop(first);
    std::thread::scope(|s| {
        for _ in 0..2 {
            s.spawn(|| {
                for _ in 0..100 {
                    *data.lock() += 1;
                }
            });
        }
    });
    assert_eq!(*data.lock(), 200);
}
```

## Аудит границ

- **Ссылка на данные.** Результат `deref_mut` живёт не дольше заимствования guard. Если вернуть `&'a mut T` со сроком жизни замка, клиент сможет отпустить замок и пользоваться старой ссылкой одновременно с новым владельцем.
- **Автоматические трейты.** При единственном поле `&Spin<T>` тип guard мог бы оказаться `Sync` уже при `T: Send`. Тогда две ссылки на один guard позволили бы совместно вызвать методы `Cell<u32>`. Поле `PhantomData<&'a mut T>` дополнительно требует `T: Sync` для общего доступа к guard. Для системного замка, который нужно освобождать в том же потоке, отдельно запрети перенос guard.
- **Паника.** При раскрутке стека `Drop` позволяет следующему потоку захватить замок. Проверки отравления здесь нет. Инвариант данных мог быть нарушен ещё до паники.
- **Утечка.** `mem::forget(guard)` оставит флаг занятым. Прогресс потерян, зато второй владелец не получит доступ к данным через `lock`. Не добавляй доступный извне безопасный сброс флага через `&self`.
- **Прогресс.** `spin_loop` — подсказка процессору. Она не гарантирует переключение потока. Повторный захват тем же владельцем зависнет. При долгой работе, вводе-выводе или избытке потоков используй [переход к блокирующему ожиданию](blocking-locks.md).

**Отрицательная проверка.** В отдельном тесте компиляции потребуй `Sync` для `spin::Guard<'static, std::cell::Cell<u32>>`. Ожидай отказ по `Cell<u32>: Sync`. Одновременно `spin::Spin<std::cell::Cell<u32>>` должен удовлетворять `Sync`. Эти проверки различают свойства контейнера и выданного доступа.
