from decimal import Decimal

D = Decimal

actual_billing = D("2615396.64")
actual_collections = D("2144115.07")
forecast_billing = D("662645.43")
forecast_collections = D("573467.88")
october_arrears = D("126877.55")
october_arrears_baseline = D("47561.73")


def percentage(numerator, denominator):
    return (numerator / denominator * 100).quantize(D("0.01"))


checks = {
    "Actual collection rate (%)": (
        percentage(actual_collections, actual_billing),
        D("81.98"),
    ),
    "Forecast collection rate (%)": (
        percentage(forecast_collections, forecast_billing),
        D("86.54"),
    ),
    "Forecast collection gap (RM)": (
        forecast_billing - forecast_collections,
        D("89177.55"),
    ),
    "October arrears above baseline (RM)": (
        october_arrears - october_arrears_baseline,
        D("79315.82"),
    ),
}

failed = False

for name, (calculated, dashboard_value) in checks.items():
    if calculated == dashboard_value:
        print(f"PASS | {name}: {calculated:,.2f}")
    else:
        failed = True
        print(f"FAIL | {name}: calculated {calculated}, dashboard {dashboard_value}")

if failed:
    raise SystemExit(1)
