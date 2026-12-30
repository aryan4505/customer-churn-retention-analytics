from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "telecom_customers.csv"
OUT = ROOT / "powerbi_data"
OUT.mkdir(exist_ok=True)

def load_and_clean(path=DATA_FILE):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()
    df = df.drop_duplicates(subset=["customer_id"]).copy()
    df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
    df["total_charges"] = pd.to_numeric(df["total_charges"], errors="coerce")
    df["monthly_charges"] = df["monthly_charges"].fillna(df["monthly_charges"].median())
    df["total_charges"] = df["total_charges"].fillna(df["monthly_charges"] * df["tenure_months"])
    df["churn"] = df["churn"].astype(str).str.strip().str.title()
    df = df[df["churn"].isin(["Yes", "No"])].copy()
    df["churn_flag"] = (df["churn"] == "Yes").astype(int)
    df["tenure_band"] = pd.cut(df["tenure_months"], bins=[0,6,12,24,48,72],
        labels=["0-6 months","7-12 months","13-24 months","25-48 months","49-72 months"])
    df["monthly_revenue_at_risk"] = df["monthly_charges"] * df["churn_flag"]
    return df

def export_outputs(df):
    kpis = pd.DataFrame([{
        "total_customers":len(df),
        "churned_customers":int(df["churn_flag"].sum()),
        "churn_rate_pct":round(df["churn_flag"].mean()*100,2),
        "retention_rate_pct":round((1-df["churn_flag"].mean())*100,2),
        "monthly_recurring_revenue":round(df["monthly_charges"].sum(),2),
        "monthly_revenue_at_risk":round(df["monthly_revenue_at_risk"].sum(),2)
    }])
    kpis.to_csv(OUT/"executive_kpis.csv",index=False)
    for col,filename in [("contract_type","contract_analysis.csv"),("internet_service","internet_service_analysis.csv"),("payment_method","payment_analysis.csv"),("tenure_band","tenure_analysis.csv"),("gender","gender_analysis.csv"),("senior_citizen","senior_citizen_analysis.csv")]:
        result=df.groupby(col,dropna=False,observed=False).agg(
            customers=("customer_id","nunique"),churned_customers=("churn_flag","sum"),
            monthly_revenue=("monthly_charges","sum"),monthly_revenue_at_risk=("monthly_revenue_at_risk","sum")).reset_index()
        result["churn_rate_pct"]=(result["churned_customers"]/result["customers"]*100).round(2)
        result.to_csv(OUT/filename,index=False)
    df.to_csv(OUT/"cleaned_customer_data.csv",index=False)
    print(f"Processed {len(df):,} unique customers.")
    print(f"Churn rate: {kpis.loc[0,'churn_rate_pct']}%")
    print(f"Power BI files exported to: {OUT}")

if __name__ == "__main__":
    export_outputs(load_and_clean())
