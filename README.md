# Bluestock Mutual Fund Analytics

## Project Overview
Bluestock Mutual Fund Analytics is a data analytics project developed as part of the Bluestock Fintech internship.

The project analyzes mutual fund data to understand NAV trends, scheme performance, investor transactions, SIP inflows, Assets Under Management (AUM), and portfolio allocation.

## Team Details
- **Group:** 31FMBF
- **Team Members:**
  - Puvvada Jay Chand
  - Koushalya Palei
  - Vishal Shivaji Halgare

## Objectives
- Collect and inspect mutual fund datasets.
- Clean and preprocess financial data.
- Store structured data in an SQLite database.
- Perform SQL-based analysis.
- Conduct Exploratory Data Analysis (EDA).
- Develop interactive dashboards using Power BI.
- Identify useful financial and investor insights.

## Datasets
The project uses 10 datasets:

| Dataset | Records |
|---|---:|
| Fund Master | 40 |
| NAV History | 46,000 |
| Scheme Performance | 40 |
| Investor Transactions | 32,778 |
| Portfolio Holdings | 322 |
| Benchmark Indices | 8,050 |
| Monthly SIP Inflows | 48 |
| Category Inflows | 144 |
| AUM by Fund House | 90 |
| Industry Folios | 21 |

## Technologies Used
- Python
- Pandas and NumPy
- SQL and SQLite
- Jupyter Notebook
- Plotly
- Power BI
- Git and GitHub

## Project Structure
- `data/` – Raw and processed datasets
- `notebooks/` – Analysis notebooks
- `sql/` – SQL queries
- `dashboard/` – Dashboard-related files
- `reports/` – Project reports and EDA charts
- `EDA_Analysis.ipynb` – Exploratory Data Analysis notebook
- `bluestock_mf.db` – SQLite database
- `requirements.txt` – Python dependencies
- `Mutual_Fund_Analytics_Dashboard.pbix` – Power BI dashboard

## Key Findings
- SBI Mutual Fund recorded approximately ₹12.5 lakh crore AUM in December 2025.
- Monthly SIP inflows reached approximately ₹31,002 crore in December 2025.
- Investor folios increased from 13.26 crore in January 2022 to 26.12 crore in December 2025.
- The 26–35 age group had the highest transaction record count.
- Banking had the highest average sector allocation at 19.18%.

## Dashboard
The Power BI dashboard contains two pages:
1. Mutual Fund Overview
2. Portfolio & Investor Analysis

## How to Set Up
1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Create and activate a Python virtual environment.
4. Install dependencies using:

```bash
pip install -r requirements.txt
```

5. Open `EDA_Analysis.ipynb` in Jupyter Notebook to explore the analysis.
6. Open `Mutual_Fund_Analytics_Dashboard.pbix` in Power BI Desktop to view the dashboard.

## Run the Complete Data Pipeline

The project includes an automated Python script to run the complete data processing workflow.

Run the following command from the project folder after activating the virtual environment:

```bash
python run_pipeline.py
```

The script automatically:
1. Checks the availability of raw datasets.
2. Cleans and preprocesses all 10 datasets.
3. Validates data quality.
4. Creates a backup of the existing SQLite database.
5. Rebuilds the SQLite database with cleaned data.
6. Executes SQL verification queries.

If the pipeline completes successfully, it displays:

`PIPELINE COMPLETED SUCCESSFULLY!`

**Note:** Keep the raw datasets inside the `data/raw/` folder before running the pipeline.
## Organization
Bluestock Fintech

**Project Group:** 31FMBF  
**Date:** November 2026