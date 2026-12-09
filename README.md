# APEX Financial Analytics

A financial analytics project focused on transforming property finance data into actionable business insights.

## Context

Developed during my internship as a data analytics project for financial performance monitoring.

## What this project demonstrates

- Data cleaning and preparation
- Financial KPI analysis
- Power BI dashboard development
- Forecasting and trend analysis
- Financial anomaly detection
- Data modeling with SQL and Supabase
- Presenting insights through a Flutter interface

## Business questions

- How much was billed and collected?
- What is the current collection rate?
- How are closing arrears changing?
- What will the next billing amounts be?
- What will the next collection amounts be?
- What will the future closing arrears look like?
- How is the future collection rate expected to change?
- Which financial values are unusual or require investigation?

## Analytical methods

- Historical KPI analysis using Power BI and DAX
- Forecasting billing, collection, closing arrears, and collection rate using Python
- Financial anomaly detection using Python
- Interactive dashboard reporting in Power BI
- Application-based presentation using Flutter

## Analysis approach

- SQL prepares and validates monthly financial data.
- Python forecasts billing, collection, and closing arrears.
- Python identifies unusual financial values for investigation.
- Power BI uses DAX to present KPIs, trends, forecasts, and anomalies.
- Flutter displays selected insights through the application interface.

## Featured analysis: Rising closing arrears

Closing arrears rose by **RM57,194.24** from August to October 2026. I used Power BI to compare arrears and collection trends, identify October’s deviations from historical baselines, and recommend which records finance should reconcile before using the forecast for planning.

[Read the Power BI case study](powerbi/insight-case-study.md)

## Power BI dashboard preview

### Financial Overview

![Financial Overview](powerbi/screenshots/financial-overview.png)

### Forecast and Planning

![Forecast and Planning](powerbi/screenshots/forecast-planning.png)

### Financial Anomalies

![Financial Anomalies](powerbi/screenshots/financial-anomalies.png)

## Tools

Python · Power BI · DAX · SQL · PostgreSQL · Supabase · Flutter

## Documentation

- [Analysis Methodology](docs/analysis-methodology.md)
- [Data Dictionary](docs/data-dictionary.md)
- [Analytics Architecture](docs/architecture.md)
- [Power BI Analysis](powerbi/README.md)
