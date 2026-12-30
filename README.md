# Customer Churn & Retention Analytics

An end-to-end data analytics project that analyses customer churn patterns, identifies customer segments associated with higher churn, and presents business insights through an interactive Power BI dashboard.

## Dashboard Preview

![Customer Churn and Retention Analytics Dashboard](screenshot/dashboard.png)

*Power BI dashboard featuring customer KPIs, contract analysis, tenure analysis, internet service analysis and interactive filters.*

## Project Overview

Customer churn is a major challenge for subscription-based businesses. Understanding why customers leave helps businesses improve retention strategies and identify customer segments that may need attention.

This project uses Python, SQL and Power BI to:
- Clean and prepare customer data.
- Analyse customer churn patterns.
- Compare churn across contract types and customer segments.
- Analyse customer tenure and payment behaviour.
- Generate business-focused analytical datasets.
- Visualise findings through an interactive Power BI dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| SQLite | SQL-based analysis |
| SQL | Business queries and aggregations |
| Power BI | Interactive dashboard and visualisation |
| DAX | Dashboard calculations |
| Git & GitHub | Version control |

## Project Architecture

```text
Customer Churn Analytics
        |
        v
 Customer Dataset (CSV)
        |
        v
 Python Data Processing
        |
        +------------------+
        |                  |
        v                  v
 Data Cleaning       Feature Analysis
        |                  |
        +--------+---------+
                 |
                 v
          Processed CSVs
                 |
        +--------+---------+
        |                  |
        v                  v
    SQLite SQL         Power BI
    Analysis           Dashboard
        |                  |
        v                  v
 Business Insights   Visual Insights
```

## Project Structure

```text
customer_churn_retention_analytics/
│
├── data/
│   └── telecom_customers.csv
│
├── src/
│   ├── analyze_churn.py
│   └── run_sqlite_analysis.py
│
├── sql/
│   └── analysis_queries.sql
│
├── powerbi_data/
│   ├── executive_kpis.csv
│   ├── contract_analysis.csv
│   ├── tenure_analysis.csv
│   ├── payment_analysis.csv
│   ├── internet_service_analysis.csv
│   ├── gender_analysis.csv
│   └── senior_citizen_analysis.csv
│
├── docs/
│   └── power_bi_guide.md
│
├── screenshots/
│   └── customer_churn_dashboard.png
│
├── tests/
│   └── test_analysis.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset

The project uses a synthetic telecom customer dataset containing 2,500 customer records.

The dataset includes customer information such as:
- Customer demographics
- Contract type
- Internet service
- Customer tenure
- Monthly charges
- Payment method
- Churn status

**Data disclosure:** The dataset is synthetic and generated for educational and portfolio purposes. It does not represent actual customer records or results from a real company.

## Data Analysis

### 1. Python Analysis

Python is used to:
- Load and inspect customer records.
- Handle missing values.
- Clean and prepare the dataset.
- Analyse customer churn.
- Calculate customer and revenue-related metrics.
- Export analytical datasets for Power BI.

### 2. SQL Analysis

SQLite is used to perform business analysis through SQL queries, including:
- Overall customer churn.
- Churn rate by contract type.
- Customer tenure analysis.
- Customer charge analysis.
- Comparison of churn across customer segments.

### 3. Power BI Dashboard

The dashboard presents:

**Key Performance Indicators**
- Total Customers
- Churned Customers
- Customer Churn Rate
- Monthly Revenue at Risk

**Visualisations**
- Churn Rate by Contract Type
- Customer Churn by Tenure
- Churn by Internet Service

**Interactive Filters**
- Contract Type
- Internet Service
- Gender

## Key Analytical Findings

Based on the generated dataset:

| Metric | Result |
|---|---:|
| Total Customers | 2,500 |
| Churned Customers | 828 |
| Overall Churn Rate | 33.12% |
| Month-to-month Contract Churn Rate | 44.85% |
| One-year Contract Churn Rate | 18.21% |
| Two-year Contract Churn Rate | 19.22% |

### Business Observations

1. Month-to-month contract customers have a higher churn rate than customers on longer contracts.
2. Contract duration is an important dimension for customer retention analysis.
3. Customer tenure can help identify segments that require further retention investigation.
4. Customer service and internet service segments can be compared to identify differences in churn behaviour.

*These are descriptive findings from synthetic data, not verified conclusions about a real telecom business.*

## How to Run the Project

### Prerequisites

- Python 3.11 or compatible version
- Power BI Desktop
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/aryan4505/customer-churn-retention-analytics.git
```

```bash
cd customer-churn-retention-analytics
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run Python analysis

```bash
python src/analyze_churn.py
```

### Step 5: Run SQL analysis

```bash
python src/run_sqlite_analysis.py
```

### Step 6: Open Power BI

Open the Power BI file:

`Customer_Churn_Retention_Analytics.pbix`

If necessary, update the source paths to the CSV files in the `powerbi_data` folder.

## Testing

Run the project tests using:

```bash
python -m unittest discover -s tests
```

## Project Limitations

- The dataset is synthetic and intended for learning and demonstration.
- The project focuses on descriptive analytics, not predictive machine learning.
- Revenue at risk is an analytical measure based on churned customers' monthly charges, not a forecast of future losses.
- The Power BI report uses pre-aggregated analytical datasets; filters may not cross-filter every visual unless a shared customer-level data model and relationships are implemented.

## Future Improvements

- Build a unified customer-level Power BI data model.
- Add customer churn prediction using machine learning.
- Develop customer retention segmentation.
- Add automated data refresh.
- Build a cloud-based analytics pipeline.

## Author

**Aryan Diwan**

Aspiring Data Analyst | Data Engineer

GitHub: [aryan4505](https://github.com/aryan4505)

---

*This project was developed as a hands-on portfolio project to demonstrate practical skills in Python, SQL, data analysis and Power BI.*