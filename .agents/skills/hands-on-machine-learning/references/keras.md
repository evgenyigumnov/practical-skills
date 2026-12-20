# Построение нейросети в Keras

Keras собирает нейросеть из слоёв и связывает её с функцией потерь и процедурой оптимизации. Сначала согласуй формы входа и цели, смысл выходов и функцию потерь. Для проблем с обучением открой [диагностику](training.md).

## Начни с формы входа и цели

Обозначь размер батча B, число признаков D, число классов K. У полносвязного слоя с H выходами и смещением `D × H + H` обучаемых параметров. Например, 20 входов и 32 нейрона дают 672 параметра. Стек линейных слоёв без нелинейности сводится к одному аффинному преобразованию. Нелинейная активация между слоями позволяет строить более сложные зависимости.

| Задача | Разметка | Выход | Потери |
|---|---|---|---|
| Одно вещественное значение | [B, 1] | Dense(1), линейный | MSE, MAE или Huber |
| Бинарная | [B, 1] с 0/1 | Dense(1), sigmoid | BinaryCrossentropy |
| Несколько флагов на объект | [B, K] с 0/1 | Dense(K), sigmoid | BinaryCrossentropy по меткам |
| Один класс из K, целые индексы | [B] с 0…K−1 | Dense(K), softmax | SparseCategoricalCrossentropy |
| Один класс из K, one-hot | [B, K] | Dense(K), softmax | CategoricalCrossentropy |

В строках классификации можно убрать выходную активацию и передавать логиты в соответствующую функцию потерь с `from_logits=True`. При выдаче вероятностей примени sigmoid или softmax один раз. Для бинарных логитов порог вероятности 0,5 соответствует баллу 0.

## Выбери интерфейс

- **Sequential** для одной цепочки слоёв. Начни с небольшой сети и сравни с простой моделью для тех же данных.
- **Functional API** для нескольких входов, общих слоёв, пропускных связей и нескольких выходов. Дай выходам имена и проверь масштаб слагаемых суммарной потери.
- **Подкласс Model** для нестандартного вычисления. Явно передавай `training` в зависимые от режима слои и проверь [сохранение и градиенты](tensorflow.md).

## Минимальная проверка классификатора

Пример использует `tf.keras`. X — конечные массивы чисел формы [B, D], y — целые индексы формы [B]. Классы и разбиение заданы до вызова. Статистика нормализации вычисляется только на train.

```python
import tensorflow as tf

def train_classifier(x_train, y_train, x_val, y_val, k):
    keras = tf.keras
    keras.utils.set_random_seed(42)
    norm = keras.layers.Normalization(axis=-1)
    norm.adapt(x_train)
    model = keras.Sequential([
        keras.Input(shape=(x_train.shape[1],)),
        norm,
        keras.layers.Dense(32, activation="relu", kernel_initializer="he_normal"),
        keras.layers.Dense(k),
    ])
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=1e-3),
        loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True),
        metrics=[keras.metrics.SparseCategoricalAccuracy()],
    )
    stop = keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=4, restore_best_weights=True,
    )
    history = model.fit(x_train, y_train, validation_data=(x_val, y_val),
                        epochs=40, batch_size=32, callbacks=[stop], verbose=0)
    probs = tf.nn.softmax(model(x_val[:2], training=False), axis=-1)
    tf.debugging.assert_near(tf.reduce_sum(probs, axis=-1),
                             tf.ones_like(probs[:, 0]))
    return model, history.history
```

Числа в примере — стартовые значения. Проверь формы в `model.summary()`, соответствие индексов словарю классов, конечность потерь и качество по классам. При дисбалансе одной accuracy мало. Для независимых флагов сумма вероятностей не обязана равняться единице.

При подборе ширины, глубины и темпа обучения задай бюджет и одну валидационную цель. После выбора сохрани модель вместе с порядком классов. [Сравни прогнозы до и после загрузки](production.md) на одинаковом входе.
