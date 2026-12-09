# Python Validation

[validate_dashboard_kpis.py](validate_dashboard_kpis.py) recalculates four values from the APEX Power BI report and compares them with the figures shown on the dashboard.

| Check | How it is calculated |
|---|---|
| Recorded collection rate | Recorded collections divided by recorded billing |
| Forecast collection rate | Forecast collections divided by forecast billing |
| Expected net collection gap | Forecast billing minus forecast collections |
| October arrears above baseline | Recorded closing arrears minus the historical baseline |

## Run the checks

From the repository root, run:

```bash
python analytics/validate_dashboard_kpis.py
```

All four checks should print `PASS`. The script uses Python’s standard library and figures from the report screenshots. Its scope is arithmetic verification. See the [analysis methodology](../docs/analysis-methodology.md) for how the forecasts were backtested.
