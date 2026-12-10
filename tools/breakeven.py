#!/usr/bin/env python3
"""Break-even hours for an hourly-capped VPS plan vs its monthly cap.

Formula from https://serverbudget.com/cheap-vps-hourly-monthly-annual-cost:
    break_even_hours = cap_monthly / rate_hourly

Usage:
    python breakeven.py HOURLY_RATE MONTHLY_CAP
    python breakeven.py --self-test

No network access. Pure arithmetic on inputs you supply.
"""
import sys


def break_even_hours(rate_hourly, cap_monthly):
    if rate_hourly <= 0 or cap_monthly <= 0:
        raise ValueError("rate and cap must be > 0")
    return cap_monthly / rate_hourly


def main(argv):
    if "--self-test" in argv:
        cases = [
            (0.00595, 4, 672.27),
            (0.00893, 6, 671.89),
            (0.01786, 12, 671.89),
            (0.02679, 18, 671.89),
            (0.03571, 24, 672.08),
            (0.07143, 48, 671.99),
            (0.14286, 96, 671.99),
        ]
        ok = True
        for rate, cap, expected in cases:
            got = round(break_even_hours(rate, cap), 2)
            status = "OK" if abs(got - expected) < 0.01 else "MISMATCH"
            ok = ok and status == "OK"
            print(f"{rate:.5f} / {cap:>3} -> {got:.2f} h (source {expected:.2f}) {status}")
        return 0 if ok else 1
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        rate, cap = float(argv[0]), float(argv[1])
    except ValueError:
        print("rate and cap must be numbers")
        return 2
    h = break_even_hours(rate, cap)
    print(f"break-even: {h:.2f} hours = {h / 24:.2f} days at 24h/day")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
