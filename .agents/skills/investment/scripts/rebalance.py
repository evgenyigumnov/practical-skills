"""Rebalance one partition of a portfolio, in a single accounting currency."""

import argparse
from fractions import Fraction
from math import ceil


def number(value):
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise argparse.ArgumentTypeError("Use a number such as 12.5") from error


def money(value):
    units = number(value) * 100
    if units < 0 or units.denominator != 1:
        raise argparse.ArgumentTypeError("Use nonnegative amounts with up to two decimals")
    return int(units)


def distribute(total, weights):
    """Allocate whole minor units by largest remainder, ties in input order."""
    if total == 0:
        return [0] * len(weights)
    denominator = sum(weights)
    exact = [Fraction(total * w, denominator) for w in weights]
    parts = [int(x) for x in exact]
    order = sorted(range(len(parts)), key=lambda i: parts[i] - exact[i])
    for i in order[:total - sum(parts)]:
        parts[i] += 1
    return parts


def rebalance(current, target, cash):
    """Amounts in minor units, target weights in percentage points."""
    if not current or len(current) != len(target):
        raise ValueError("Supply one target percentage per group")
    if min(current) < 0 or cash < 0 or min(target) < 0 or sum(target) != 100:
        raise ValueError("Use nonnegative inputs and percentages summing to 100")
    total = sum(current) + cash
    desired = distribute(total, target)
    delta = [d - c for c, d in zip(current, desired)]
    buys = distribute(cash, [max(0, d) for d in delta])
    # Unrounded target weights. A funded group with zero target requires a sale.
    minimum = None
    if not any(c and not t for c, t in zip(current, target)):
        required = max(Fraction(100 * c, t) for c, t in zip(current, target) if t)
        minimum = max(0, ceil(required) - sum(current))
    return desired, delta, buys, minimum


def amount(units):
    return ("-" if units < 0 else "") + f"{abs(units) // 100}.{abs(units) % 100:02d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current", nargs="+", type=money, required=True)
    parser.add_argument("--target", nargs="+", type=number, required=True)
    parser.add_argument("--cash", type=money, default=0)
    args = parser.parse_args()
    try:
        desired, delta, buys, minimum = rebalance(args.current, args.target, args.cash)
    except ValueError as error:
        parser.error(str(error))

    print("group  current  target  full_delta  cash_only_buy  cash_only_final  remaining_delta")
    for i, (c, d, change, buy) in enumerate(zip(args.current, desired, delta, buys), 1):
        print(i, *(amount(v) for v in (c, d, change, buy, c + buy, change - buy)), sep="  ")
    print("minimum_total_new_cash_without_sales",
          amount(minimum) if minimum is not None else "impossible")


if __name__ == "__main__":
    main()
