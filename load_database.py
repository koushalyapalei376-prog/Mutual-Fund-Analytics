
import pandas as pd
import sqlite3
from pathlib import Path
from sqlalchemy import create_engine, event

BASE_DIR = Path(__file__).resolve().parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
SQL_DIR = BASE_DIR / "sql"

DB_PATH = BASE_DIR / "bluestock_mf.db"
SCHEMA_PATH = SQL_DIR / "schema.sql"

# Create SQLite database connection
engine = create_engine(f"sqlite:///{DB_PATH}")

# Enable foreign key checking
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# Read and execute multiple SQL statements
schema = SCHEMA_PATH.read_text(encoding="utf-8")

with engine.begin() as connection:
    raw_connection = connection.connection.driver_connection
    raw_connection.executescript(schema)

print("Database schema created successfully.")

# Map cleaned CSV files to SQL tables
datasets = {
    "fund_master_cleaned.csv": "dim_fund",
    "nav_history_cleaned.csv": "fact_nav",
    "investor_transactions_cleaned.csv": "fact_transactions",
    "scheme_performance_cleaned.csv": "fact_performance",
    "aum_by_fund_house_cleaned.csv": "fact_aum",
    "portfolio_holdings_cleaned.csv": "fact_portfolio_holdings",
    "benchmark_indices_cleaned.csv": "fact_benchmark_index",
    "monthly_sip_inflows_cleaned.csv": "fact_sip_inflows",
    "category_inflows_cleaned.csv": "fact_category_inflows",
    "industry_folio_count_cleaned.csv": "fact_industry_folios"
}

# Load dimension table first, then fact tables
for filename, table_name in datasets.items():

    file_path = PROCESSED_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    df = pd.read_csv(file_path)

    # Convert date columns to text for SQLite consistency
    for col in df.columns:
        if col == "date" or col == "month" or col == "transaction_date" or col == "launch_date" or col == "portfolio_date":
            df[col] = pd.to_datetime(
                df[col],
                errors="coerce"
            ).dt.strftime("%Y-%m-%d")

    # Load rows without replacing the schema
    df.to_sql(
        table_name,
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(df)} rows into {table_name}")

# Verify row counts
print("\nDATABASE ROW COUNT VERIFICATION")

with engine.connect() as connection:
    for table_name in datasets.values():
        count = connection.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table_name}"
        ).scalar()

        print(f"{table_name}: {count}")

# Create date dimension from actual observed dates
date_columns = {
    "fact_nav": "date",
    "fact_transactions": "transaction_date",
    "fact_aum": "date",
    "fact_portfolio_holdings": "portfolio_date",
    "fact_benchmark_index": "date",
    "fact_sip_inflows": "month",
    "fact_category_inflows": "month",
    "fact_industry_folios": "month"
}

all_dates = set()

with engine.connect() as connection:
    for table, column in date_columns.items():
        values = connection.exec_driver_sql(
            f"SELECT DISTINCT {column} FROM {table} WHERE {column} IS NOT NULL"
        ).fetchall()

        all_dates.update(row[0] for row in values)

date_df = pd.DataFrame({"full_date": sorted(all_dates)})

date_df["date_key"] = pd.to_datetime(
    date_df["full_date"]
).dt.strftime("%Y%m%d").astype(int)

date_df["year"] = pd.to_datetime(date_df["full_date"]).dt.year
date_df["month"] = pd.to_datetime(date_df["full_date"]).dt.month
date_df["quarter"] = pd.to_datetime(date_df["full_date"]).dt.quarter
date_df["month_name"] = pd.to_datetime(date_df["full_date"]).dt.month_name()

date_df = date_df[
    ["date_key", "full_date", "year", "month", "quarter", "month_name"]
]

date_df.to_sql(
    "dim_date",
    con=engine,
    if_exists="append",
    index=False
)

print("\nDate dimension loaded:", len(date_df), "dates")

# Check foreign key integrity
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "PRAGMA foreign_key_check"
    ).fetchall()

print("Foreign key violations:", len(result))

if result:
    print(result[:10])
    raise ValueError("Foreign key validation failed.")

print("\nDATABASE LOADING COMPLETED SUCCESSFULLY")
print("Database file:", DB_PATH)

engine.dispose()
