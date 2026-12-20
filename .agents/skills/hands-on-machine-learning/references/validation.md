# Оценка качества и выбор модели

Валидация оценивает решения на отложенных данных и помогает выбирать модель и её параметры. Схема разбиения должна имитировать использование модели после запуска. Тест сохраняют для финальной оценки, поскольку многократный подбор по нему сам приспосабливается к его примерам.

## Подбери разбиение под будущие запросы

Валидация помогает принимать решения во время разработки. Тест оценивает уже зафиксированное решение. До исследования зависимостей зарезервируй тест и сохрани ключи строк или границы периодов. При обновлении выгрузки один и тот же seed не гарантирует прежнего состава частей.

| Будущее применение | Разбиение | Контроль |
|---|---|---|
| Независимые объекты из той же совокупности | Случайное, для классификации при необходимости стратифицированное | Число примеров каждого класса в каждом фолде |
| Новые пользователи, здания, устройства | По ключу объекта, например GroupKFold внутри train | Пересечение групп пусто, включая дубликаты |
| Новый район или домен | По территории или источнику | Условия проверки похожи на новую область |
| Будущий период | Скользящая или расширяющаяся история | К дате обучения известны все метки train, учтены горизонт и задержка |
| Обучение на одном источнике, применение на другом | Отложи train-dev из исходного источника и validation/test из целевого | Сопоставь ошибки на train, train-dev и validation |

Хороший train и слабый train-dev указывают на возможное переобучение. Если train-dev хорош, а целевая валидация слаба, проверь сдвиг распределений, способ измерения и разметку. При нескольких ограничениях сочетай их. Например, для новых устройств в будущем выдели и устройства, и период.

## Свяжи метрику с ценой ошибки

- `MAE = mean(abs(y − ŷ))` измеряет среднюю абсолютную ошибку в единицах цели. Пример постоянного прогноза — медиана обучающих целей.
- `RMSE = sqrt(mean((y − ŷ)²))` сильнее реагирует на крупные промахи. Для постоянного прогноза используй среднее train.
- При разной цене недооценки и переоценки посчитай потери в единицах решения. Для классификации используй [явную матрицу ошибок](classification.md).

При абсолютных ошибках 0, 0, 9 минут MAE равна 3 минутам, RMSE равна √27 ≈ 5,20 минуты. Реши, важен ли длинный хвост. Проверь квантили и систематическое смещение по группам.

## Сравни кандидатов одинаково

Следующая функция принимает тренировочную таблицу pandas, числовую цель, идентификаторы групп и необученный конвейер, например `delivery_model()` из [раздела о данных](data.md). Тест уже отложен по группам. Группы передаются отдельно от признаков.

```python
import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import GroupKFold, cross_val_score

def compare_mae(X, y, groups, candidate):
    groups = np.asarray(groups)
    if np.unique(groups).size < 3:
        raise ValueError("Для трёх фолдов нужны хотя бы три группы")
    folds = list(GroupKFold(n_splits=3).split(X, y, groups))
    for tr, va in folds:
        assert not set(groups[tr]).intersection(groups[va])
    scores = {}
    for name, model in [("median", DummyRegressor(strategy="median")),
                        ("candidate", candidate)]:
        scores[name] = -cross_val_score(
            model, X, y, cv=folds, scoring="neg_mean_absolute_error",
            error_score="raise",
        )
    return scores, scores["median"] - scores["candidate"]
```

Положительная разность означает выигрыш в единицах цели. Сравни разности по фолдам, среднее и разброс. Отрицательный знак у ошибок в Scikit-Learn связан с максимизацией оценки. Стандартное отклонение между фолдами не даёт доверительного интервала. При разных размерах фолдов различай среднее по фолдам и по объектам.

## Проверь весь путь на учебных данных

Пусть приложение оценивает длительность доставки для новых магазинов. Код ниже включает разбиение, модель и тестовые данные. Нужны pandas, NumPy и Scikit-Learn. У каждого магазина два заказа. Идентификатор магазина передаётся отдельно и не входит в признаки.

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def delivery_model():
    numbers = make_pipeline(
        SimpleImputer(strategy="median", add_indicator=True),
        StandardScaler(),
    )
    zones = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore"),
    )
    features = ColumnTransformer([
        ("num", numbers, ["items", "distance_km"]),
        ("cat", zones, ["zone"]),
    ], remainder="drop")
    return make_pipeline(features, Ridge(alpha=1.0, solver="lsqr"))

def compare_mae(X, y, groups, candidate):
    groups = np.asarray(groups)
    if np.unique(groups).size < 3:
        raise ValueError("Для трёх фолдов нужны хотя бы три группы")
    folds = list(GroupKFold(n_splits=3).split(X, y, groups))
    for tr, va in folds:
        assert not set(groups[tr]).intersection(groups[va])
    scores = {}
    models = [
        ("median", DummyRegressor(strategy="median")),
        ("candidate", candidate),
    ]
    for name, model in models:
        scores[name] = -cross_val_score(
            model, X, y, cv=folds, scoring="neg_mean_absolute_error",
            error_score="raise",
        )
    return scores, scores["median"] - scores["candidate"]

orders = pd.DataFrame({
    "items": [1, 3, 2, 4, 1, 6, 3, 1, 2, 5, 2, 4],
    "distance_km": [2, 4, 1, 7, 2, 6, 3, 1, np.nan, 8, 4, 5],
    "zone": ["A", "B", "A", "B", "B", "A", "B", "A", "A", "B", "C", "C"],
})
minutes = np.array([13, 21, 12, 31, 14, 30, 19, 10, 18, 36, 22, 25])
shops = np.repeat(np.arange(6), 2)
scores, gain = compare_mae(orders, minutes, shops, delivery_model())
assert gain.shape == (3,) and np.isfinite(gain).all()
print(scores, gain)
```

Зона C встречается только у последнего магазина. В одном фолде она будет новой для модели. Ещё один заказ проверяет обработку пропуска. Ожидай по три конечных значения MAE для каждого метода. Разность положительна, если кандидат лучше медианного ориентира. Размер выигрыша на этих вымышленных заказах ничего не говорит о качестве на реальных данных.

## Настрой и зафиксируй решение

1. Проверь доступность признаков, обучай все преобразования внутри фолда. Ресемплинг проводи только на тренировочной части.
2. Для малого числа комбинаций используй GridSearchCV. Для широких диапазонов задай бюджет RandomizedSearchCV, масштабные параметры ищи по порядкам величины. Используй исходную схему разбиения и согласованную метрику.
3. Для анализа ошибок получи прогнозы на объектах вне обучения соответствующей модели. Если нужна оценка процедуры настройки без отдельного теста, применяй вложенную валидацию с повторением подбора внутри каждого внешнего фолда.
4. Зафиксируй гиперпараметры и правило решения. Переобучи конвейер на доступной разработочной части с учётом отложенных данных для калибровки. Проверь на тесте. Любая последующая подгонка по этому результату требует новой независимой оценки.

В отчёте сохрани версию данных, разбиение, базу сравнения, метрику с единицами и направлением улучшения, разброс и случаи, где модель уступает.
