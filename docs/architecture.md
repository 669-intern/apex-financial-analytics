# APEX Analytics Architecture

```mermaid
flowchart TD
    A[Supabase financial data] --> B[SQL preparation and validation]
    B --> C[Python forecasting and anomaly detection]
    B --> D[Power BI semantic model]
    C --> D
    D --> E[DAX measures and report visuals]
    B --> F[Flutter dashboard]
    C --> F
```

## Component responsibilities

### Supabase

Stores the source property and financial records.

### SQL

Prepares, joins, filters, and validates the data.

### Python

Generates forecasts and identifies unusual financial values.

### Power BI

Provides the main analytical report using the prepared data and DAX measures.

### Flutter

Displays selected financial insights through the application interface.

## Main principle

Power BI is the primary analytics and reporting layer. Flutter is a secondary presentation layer using the same prepared financial data.
