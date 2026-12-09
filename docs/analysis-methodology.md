# Analysis Methodology

## Project objective

APEX Financial Analytics transforms monthly property finance data into business insights using SQL, Python, Power BI, and Flutter.

The analysis focuses on:

- Billing performance
- Collection performance
- Collection rate
- Closing arrears
- Financial forecasting
- Financial anomaly detection

The main analytical output is the Power BI report. Flutter provides an application interface for displaying selected financial insights.

## Data pipeline

The project follows this workflow:

```text
Supabase financial data
        ↓
SQL data preparation and validation
        ↓
Python forecasting and anomaly analysis
        ↓
Power BI data model and DAX measures
        ↓
Power BI dashboard and Flutter display
```

Supabase stores the underlying financial records. SQL prepares the monthly dataset and applies data-quality checks. Python generates forecast and anomaly results. Power BI presents the results through interactive dashboards, while Flutter displays selected results through Supabase functions and queries.

## Data preparation

The data is analyzed at a monthly property level using a property identifier and reporting month.

The preparation process includes:

- Selecting records for the chosen property
- Ordering records chronologically
- Checking monthly data completeness
- Identifying missing billing or arrears information
- Excluding test or unsuitable records from model training
- Preserving data-quality flags for reporting
- Separating actual historical values from forecast values

Missing data is not automatically treated as zero. A missing value indicates that the source record is unavailable or incomplete.

## Financial metrics

### Total Billing

The total amount billed for the selected property and reporting period.

### Total Collection

The total amount collected for the selected property and reporting period.

### Collection Rate

Collection rate is calculated as:

```text
Collection Rate =
Total Collection / Total Billing × 100
```

For aggregated periods, the calculation uses total collection divided by total billing. Monthly collection rates are not averaged directly.

### Closing Arrears

Closing arrears represent the outstanding balance at the end of the reporting period.

Closing arrears are treated as an end-of-period balance and are not summed across months.

## Forecasting methodology

Python is used to generate forward estimates for:

- Billing
- Collection
- Closing arrears

The current analytics implementation is labelled:

```text
python-statistical-v6-preview
```

The Python implementation is aligned with the versioned Edge analytics model:

```text
edge-statistical-v6
```

### Model selection

The forecasting workflow compares:

- A trailing three-month mean
- A damped Holt trend model

The model selection process prefers the trailing mean unless the damped Holt model performs better in both:

- One-step-ahead backtesting
- Pooled multi-step backtesting

The model is selected independently for each financial metric.

### Forecast horizon

The current report demonstrates a three-month forecast horizon. The configured forecast horizon may be changed through the analytics settings.

### Forecast collection rate

The collection rate outlook is derived from forecast billing and forecast collection:

```text
Forecast Collection Rate =
Forecast Collection / Forecast Billing × 100
```

### Forecast ranges

Forecast ranges are planning bands based on historical volatility and model error.

They are not calibrated 95% prediction intervals and should not be interpreted as statistical confidence intervals.

### Forecast interpretation

The billing, collection, and closing arrears forecasts are fitted independently. They are not forced to reconcile into a complete cash-flow projection.

Forecasts should therefore be treated as planning estimates rather than accounting entries or guaranteed outcomes.

## Forecast validation

Forecast performance is evaluated through expanding-window backtesting.

The validation process:

1. Uses earlier historical months as training data.
2. Predicts later known months.
3. Compares predictions with actual values.
4. Calculates Mean Absolute Error.
5. Compares the candidate forecasting methods.
6. Selects the better-performing method according to the configured rules.

The current preview dataset contains limited historical observations. The forecast results should therefore be considered preliminary.

Backtesting helps assess model behaviour on historical data, but it does not guarantee future forecast accuracy.

## Anomaly detection methodology

Anomalies are identified by comparing an observed monthly value with a historical baseline.

The anomaly process evaluates financial metrics such as:

- Billing
- Collection
- Collection rate
- Closing arrears
- Electricity bills
- Water bills

For each metric and month, the process records:

- Observed value
- Historical baseline
- Difference
- Percentage difference
- Robust statistical score where available
- Severity
- Direction of change
- Number of baseline months

The baseline is generally based on the median of previous observations. A robust deviation calculation using the median absolute deviation is used where sufficient historical data exists.

Severity levels may include:

- High
- Medium
- Low
- Review or informational status

An anomaly is a review signal. It does not prove that an accounting error, fraud, or operational problem has occurred.

## Power BI implementation

Power BI is the main reporting and analytical layer.

The report contains:

- Financial Overview
- Forecast and Planning
- Financial Anomalies

The report model includes dimensions, actual financial data, forecast results, anomaly results, and status information.

DAX measures are used to support:

- Total billing
- Total collection
- Collection rate
- Closing arrears
- Forecast comparisons
- Forecast collection rate
- Collection gaps
- Anomaly summaries

Power BI is used to provide:

- KPI cards
- Monthly trend analysis
- Forecast-versus-recorded comparisons
- Financial anomaly tables
- Severity breakdowns
- Property and time filtering

## Flutter implementation

Flutter provides an application interface for selected financial insights.

The Flutter dashboard retrieves data through Supabase RPCs, database queries, and backend functions. It displays:

- Financial KPIs
- Monthly trends
- Forecast summaries
- Anomaly information
- Property-specific financial results

Flutter does not execute Power BI DAX directly. Power BI and Flutter use the same financial concepts and prepared source data, but they are separate presentation implementations.

## Limitations

- Forecast accuracy depends on the quality and length of historical data.
- The current preview uses a limited number of eligible historical months.
- Forecast ranges are heuristic planning ranges.
- Independent forecasts are not a reconciled cash-flow projection.
- Anomaly flags require human investigation.
- Missing data is not equivalent to zero.
- Test, draft, or unverified records should not be used as normal historical observations.
- The public portfolio version must use anonymized or sample data.
- The analysis is intended for decision support and does not replace accounting review.

## Reproducibility

The analysis should be reproducible through:

- Versioned SQL preparation queries
- Versioned Python analytics code
- Documented model settings
- Power BI measures and report documentation
- Sample or anonymized input data
- Data-quality and validation notes

The project should clearly distinguish between historical actuals, forecast results, and anomaly signals.
