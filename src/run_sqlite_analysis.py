from pathlib import Path
import sqlite3
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
CSV=ROOT/"data"/"telecom_customers.csv"
DB=ROOT/"data"/"customer_churn.db"

def main():
    raw=pd.read_csv(CSV)
    with sqlite3.connect(DB) as conn:
        raw.to_sql("customers",conn,if_exists="replace",index=False)
        queries={
          "Overall churn":"""SELECT COUNT(*) total_customers,
          SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END) churned_customers,
          ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
          FROM customers""",
          "Churn by contract":"""SELECT contract_type,COUNT(*) customers,
          ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
          FROM customers GROUP BY contract_type ORDER BY churn_rate_pct DESC""",
          "Churn by internet":"""SELECT internet_service,COUNT(*) customers,
          ROUND(100.0*SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) churn_rate_pct
          FROM customers GROUP BY internet_service ORDER BY churn_rate_pct DESC"""
        }
        for title,query in queries.items():
            print("\\n--- "+title+" ---")
            print(pd.read_sql_query(query,conn).to_string(index=False))
    print(f"SQLite database created: {DB}")

if __name__=="__main__": main()
