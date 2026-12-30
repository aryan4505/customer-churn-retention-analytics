-- Import data/telecom_customers.csv into SQLite as table customers.
SELECT COUNT(*) total_customers,
 SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END) churned_customers,
 ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
FROM customers;

SELECT contract_type, COUNT(*) customers,
 ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
FROM customers GROUP BY contract_type ORDER BY churn_rate_pct DESC;

SELECT internet_service, COUNT(*) customers,
 ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
FROM customers GROUP BY internet_service ORDER BY churn_rate_pct DESC;

SELECT customer_id,contract_type,tenure_months,monthly_charges
FROM customers WHERE churn='Yes' ORDER BY monthly_charges DESC LIMIT 20;

WITH tenure_groups AS (
 SELECT *, CASE WHEN tenure_months<=6 THEN '0-6 months'
 WHEN tenure_months<=12 THEN '7-12 months'
 WHEN tenure_months<=24 THEN '13-24 months'
 WHEN tenure_months<=48 THEN '25-48 months' ELSE '49-72 months' END tenure_band
 FROM customers
)
SELECT tenure_band,COUNT(*) customers,
 ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
FROM tenure_groups GROUP BY tenure_band;
