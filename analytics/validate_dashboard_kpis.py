"""Recalculate selected KPIs from the APEX Power BI report snapshots."""

from decimal import Decimal, ROUND_HALF_UP


def percentage(numerator, denominator):
    return (numerator / denominator * 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def main():
    billing = Decimal("2615396.64")
    collections = Decimal("2144115.07")
    forecast_billing = Decimal("662645.43")
    forecast_collections = Decimal("573467.88")
    october_arrears = Decimal("126877.55")
    october_baseline = Decimal("47561.73")

    checks = [
        ("Recorded collection rate (%)",
         percentage(collections, billing), Decimal("81.98")),
        ("Forecast collection rate (%)",
         percentage(forecast_collections, forecast_billing), Decimal("86.54")),
        ("Expected net collection gap (RM)",
         forecast_billing - forecast_collections, Decimal("89177.55")),
        ("October arrears above baseline (RM)",
         october_arrears - october_baseline, Decimal("79315.82")),
    ]

    for label, calculated, reported in checks:
        if calculated != reported:
            raise SystemExit(
                f"FAIL | {label}: calculated {calculated:,.2f}, "
                f"dashboard shows {reported:,.2f}"
            )
        print(f"PASS | {label}: {calculated:,.2f}")


if __name__ == "__main__":
    main()
