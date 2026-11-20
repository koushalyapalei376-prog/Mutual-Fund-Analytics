
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*05_category_inflows.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one Category Inflows CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert month into date format
df["month"] = pd.to_datetime(
    df["month"],
    errors="coerce"
)

# Convert net inflow into numeric format
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"],
    errors="coerce"
)

print("\nMissing values:")
print(df.isnull().sum())

print(
    "\nDuplicate month-category combinations:",
    df.duplicated(subset=["month", "category"]).sum()
)

if df.isnull().any().any():
    raise ValueError("Missing or invalid values found.")

if df.duplicated(subset=["month", "category"]).any():
    raise ValueError("Duplicate month-category records found.")

# Negative net inflows are valid and represent outflows.
df = df.sort_values(["month", "category"])

output_file = PROCESSED_DIR / "category_inflows_cleaned.csv"

df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nCATEGORY INFLOWS CLEANING COMPLETED")
print("Final rows:", len(df))
print("Unique categories:", df["category"].nunique())
print("Saved file:", output_file)
