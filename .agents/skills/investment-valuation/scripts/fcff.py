"""Годовой DCF для FCFF. Читает JSON из файла или stdin. Пример в references/example.md."""
import json
import math
import sys
from pathlib import Path


def fields(obj, required, optional=()):
    if not isinstance(obj, dict):
        raise ValueError("Ожидался объект JSON")
    missing = set(required) - obj.keys()
    extra = obj.keys() - set(required) - set(optional)
    if missing or extra:
        raise ValueError(f"Проверьте поля. Отсутствуют {sorted(missing)}, лишние {sorted(extra)}")


def distinct(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"Поле {key} указано повторно")
        data[key] = value
    return data


def number(value, name):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"{name} должно быть конечным числом")
    return value


def for_display(value):
    """Округление только при сериализации результата."""
    if isinstance(value, float):
        return float(format(value, ".14g"))
    if isinstance(value, dict):
        return {key: for_display(item) for key, item in value.items()}
    if isinstance(value, list):
        return [for_display(item) for item in value]
    return value


def array(obj, name):
    values = obj[name]
    if not isinstance(values, list) or not values:
        raise ValueError(f"{name} требует непустого списка")
    return values


def terminal(nopat, roic, wacc, growth):
    if growth <= -1 or wacc <= growth:
        raise ValueError("Для бессрочного роста требуется WACC > g > −1")
    cash = nopat * (1 - growth / roic)
    return cash, cash / (wacc - growth)


def calculate(model):
    fields(model, ("years", "stable"), ("bridge", "grid"))
    df = 1.0
    rows = []
    for t, year in enumerate(array(model, "years"), 1):
        fields(year, ("fcff", "wacc"))
        rate = number(year["wacc"], "wacc")
        if rate <= -1:
            raise ValueError(f"Год {t}. WACC должна превышать −1")
        df /= 1 + rate
        rows.append(dict(year=t, df=df, pv=number(year["fcff"], "fcff") * df))

    stable = model["stable"]
    keys = ("nopat_next", "roic", "wacc", "g")
    fields(stable, keys)
    nopat, roic, wacc, g = [number(stable[k], k) for k in keys]
    if nopat <= 0 or roic <= 0:
        raise ValueError("Для этой модели нужны положительные зрелые NOPAT и ROIC")
    cash, tv = terminal(nopat, roic, wacc, g)
    pv = math.fsum(row["pv"] for row in rows)
    operations = pv + tv * df
    result = dict(years=rows, pv_forecast=pv, reinvestment_rate=g / roic,
                  fcff_next=cash, tv=tv, pv_tv=tv * df, operations=operations)

    if "bridge" in model:
        bridge = model["bridge"]
        keys = ("add", "subtract", "shares")
        fields(bridge, keys)
        plus, minus, shares = [number(bridge[k], k) for k in keys]
        if plus < 0 or minus < 0 or shares <= 0:
            raise ValueError("Поправки укажите без знака, число акций должно быть положительным")
        equity = math.fsum((operations, plus, -minus))
        if abs(equity) <= 8 * sys.float_info.epsilon * max(abs(operations), plus, minus):
            equity = 0.0
        result.update(equity_residual=equity, per_share=equity / shares if equity >= 0 else None)
        if equity < 0:
            result["warning"] = "Дефицит покрытия. Требуется оценка сценариев кризиса."

    if "grid" in model:
        grid = model["grid"]
        fields(grid, ("rates", "growths"))
        values = []
        for r in array(grid, "rates"):
            for growth in array(grid, "growths"):
                r = number(r, "rates")
                growth = number(growth, "growths")
                value = None
                if r > growth > -1:
                    value = pv + df * terminal(nopat, roic, r, growth)[1]
                values.append(dict(wacc=r, g=growth, operations=value))
        result["grid"] = values
    return result


if __name__ == "__main__":
    try:
        if len(sys.argv) > 2:
            raise ValueError("Укажите один файл JSON или передайте данные через stdin")
        raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) == 2 else sys.stdin.buffer.read()
        inputs = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=distinct)
        print(json.dumps(for_display(calculate(inputs)), ensure_ascii=False, allow_nan=False, indent=2))
    except (OSError, ArithmeticError, ValueError) as error:
        sys.exit(f"Ошибка расчёта. {error}")
