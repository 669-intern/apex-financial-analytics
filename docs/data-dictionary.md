# APEX Financial Analytics Data Dictionary

## Project focus

This project focuses on using Power BI to analyze property financial performance,
including billing, collections, collection rate, closing arrears, forecasting,
and anomaly detection.

## Data pipeline

- Supabase stores the source financial data.

- SQL prepares and validates the data before it is used for analytics.

- Power BI imports the prepared data and applies DAX measures for reporting and dashboard.

- Python generates forecasting and anomaly analysis results.

- Flutter provides an application interface for displaying selected insights.

## SQL preparation layer

SQL is responsible for:

- Preparing monthly financial records
- Joining property and date information
- Calculating or exposing source financial fields
- Validating data completeness
- Providing prepared data for Power BI and Python

## Power BI model

Main model tables:

- dim_date
- dim_property
- finance_actuals
- finance_forecasts
- finance_forecast_metrics
- finance_anomalies
- finance_status

## Power BI measures

Important measures include:

- Total Billing
- Total Collection
- Collection Rate
- Closing Arrears
- FP Forecast Billing
- FP Forecast Collection
- FP Forecast Collection Rate
- FP Forecast Closing Arrears
- FP Monthly Collection Gap
- FP Total Collection Gap

## Analytical outputs

The Power BI report contains:

- Financial Overview
- Forecast and Planning
- Financial Anomalies
- KPI cards
- Trend analysis
- Forecast comparisons
- Severity analysis

## Flutter relationship

Flutter is a secondary presentation layer. It displays selected financial results from the same prepared data source, but it does not replace the Power BI report or execute the Power BI DAX measures.
