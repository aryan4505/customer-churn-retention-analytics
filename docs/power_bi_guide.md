# Power BI Dashboard Guide

Run `python src/analyze_churn.py` first. In Power BI Desktop use Get Data → Text/CSV to import `powerbi_data/cleaned_customer_data.csv` as the main detail table. You can also import the summary CSVs for precomputed views.

## Suggested visuals
- KPI cards: Total Customers, Churned Customers, Churn Rate %, Retention Rate %, Monthly Recurring Revenue, Monthly Revenue at Risk.
- Bar chart: churn rate by contract type.
- Column chart: churn rate by internet service.
- Column chart: churn rate by tenure band.
- Donut chart: customer count by churn.
- Bar chart: monthly revenue at risk by payment method.
- Slicers: contract type, internet service, payment method and gender.

## DAX measures
Create these measures on `cleaned_customer_data`:

```DAX
Total Customers = DISTINCTCOUNT(cleaned_customer_data[customer_id])

Churned Customers =
CALCULATE(
    DISTINCTCOUNT(cleaned_customer_data[customer_id]),
    cleaned_customer_data[churn] = "Yes"
)

Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0)

Retention Rate % = 1 - [Churn Rate %]

Monthly Recurring Revenue = SUM(cleaned_customer_data[monthly_charges])

Monthly Revenue at Risk =
CALCULATE(
    SUM(cleaned_customer_data[monthly_charges]),
    cleaned_customer_data[churn] = "Yes"
)
```

Format churn and retention measures as percentages and revenue measures as currency. Use the cleaned detail table for slicer-responsive visuals.
