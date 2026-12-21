# Future, Waker и Pin

При зависании запиши цепочку «кто опросил → чего не хватило → кто запомнил задачу → кто изменил состояние → кто запланировал следующий опрос». Сбой на любом звене выглядит как вечное ожидание.

## Раздели роли

- Исполнитель выбирает готовую задачу и вызывает `Future::poll` с `Pin<&mut Self>` и `&mut Context<'_>`. `Ready(output)` завершает операцию. После этого не опрашивай future повторно, если его контракт явно этого не допускает.
- При `Pending` должна существовать возможность пробуждения при появлении результата. Для вложенного future обычно достаточно передать текущий контекст. Самостоятельный источник событий хранит актуальный `Waker`. Пробуждение запрашивает новый опрос, оно не содержит результат.
- Для сетевого I/O реактор связывает уведомления ОС с ожиданиями задач. После уведомления повтори неблокирующую операцию. Готовность может устареть, а `WouldBlock` потребует дальнейшего ожидания. Учитывай правила повторной регистрации конкретного реактора.
- Если `poll` блокируется или слишком долго вычисляет, соседние задачи не получают ход. Немедленно готовый `.await` тоже может продолжить выполнение в том же опросе.

## Исключи потерянное пробуждение

При ожидании результата фоновой блокирующей операции результат и место ожидания защищай одним мьютексом. Если сначала проверить результат, а затем независимо зарегистрировать ожидание, производитель может успеть между этими действиями. Ему будет некого будить.

Ниже одноразовый сигнал с одним ожидающим. Одна критическая секция покрывает проверку и регистрацию. Отправитель отмечает готовность и извлекает `Waker` под той же блокировкой. Вызов `wake` происходит после освобождения блокировки.

```rust
use std::future::Future;
use std::pin::Pin;
use std::sync::{Arc, Mutex};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::task::{Context, Poll, Wake, Waker};

#[derive(Default)]
struct Signal(Mutex<(bool, Option<Waker>)>);

impl Signal {
    fn fire(&self) {
        let waiter = {
            let mut state = self.0.lock().unwrap();
            state.0 = true;
            state.1.take()
        };
        if let Some(w) = waiter {
            w.wake();
        }
    }
}

struct Wait<'a>(&'a Signal);

impl Future for Wait<'_> {
    type Output = ();

    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<()> {
        let mut state = self.0.0.lock().unwrap();
        if state.0 {
            Poll::Ready(())
        } else {
            state.1 = Some(cx.waker().clone());
            Poll::Pending
        }
    }
}

#[derive(Default)]
struct Calls(AtomicUsize);
impl Wake for Calls {
    fn wake(self: Arc<Self>) {
        self.0.fetch_add(1, Ordering::Relaxed);
    }
}

let signal = Signal::default();
let old = Arc::new(Calls::default());
let new = Arc::new(Calls::default());
let w1 = Waker::from(old.clone());
let w2 = Waker::from(new.clone());
let mut wait = std::pin::pin!(Wait(&signal));
assert!(wait.as_mut().poll(&mut Context::from_waker(&w1)).is_pending());
assert!(wait.as_mut().poll(&mut Context::from_waker(&w2)).is_pending());
signal.fire();
assert_eq!(old.0.load(Ordering::Relaxed), 0);
assert_eq!(new.0.load(Ordering::Relaxed), 1);
assert!(wait.as_mut().poll(&mut Context::from_waker(&w2)).is_ready());

let early = Signal::default();
early.fire();
assert!(Pin::new(&mut Wait(&early)).poll(&mut Context::from_waker(&w1)).is_ready());
```

Один слот перезаписывается следующим ожидающим. Для нескольких независимых задач потребуются отдельные регистрации или готовый примитив среды выполнения. В примере отменённое ожидание оставляет сохранённый `Waker` до сигнала, замены или уничтожения состояния. Для долгоживущего источника освобождай регистрацию при отмене, проверяя, что она всё ещё принадлежит этой задаче.

## Когда нужен Pin

Future может после начала опроса хранить ссылки на собственное состояние. `Pin<P>` выражает гарантию стабильного адреса объекта за указателем, если тот требует закрепления. Сам указатель `Pin<Box<F>>` можно перемещать. `Unpin` означает, что тип не полагается на эту гарантию.

Для ожидания на месте используй `std::pin::pin!`, для хранения закреплённого объекта во владении — `Box::pin`. Для повторного опроса передавай `as_mut()`. Если обёртка содержит закреплённое поле, выбери безопасное представление или проверенную проекцию. Ручное перемещение поля `!Unpin` может нарушить обещание закрепления.
