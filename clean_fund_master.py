
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*01_fund_master.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one Fund Master CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="coerce")
df["launch_date"] = pd.to_datetime(
    df["launch_date"], errors="coerce"
)

df["expense_ratio_pct"] = pd.to_numeric(
    df["expense_ratio_pct"], errors="coerce"
)

df["exit_load_pct"] = pd.to_numeric(
    df["exit_load_pct"], errors="coerce"
)

# Remove duplicate scheme codes
df = df.drop_duplicates(subset=["amfi_code"], keep="last")

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate scheme codes
print("\nDuplicate AMFI codes:", df["amfi_code"].duplicated().sum())

# Validate scheme codes
if df["amfi_code"].isna().any():
    raise ValueError("Invalid AMFI codes found.")

if df["launch_date"].isna().any():
    raise ValueError("Invalid launch dates found.")

if df["amfi_code"].duplicated().any():
    raise ValueError("Duplicate AMFI codes found.")

if df.isnull().any().any():
    raise ValueError("Missing values found. Review before saving.")

# Sort
df = df.sort_values("amfi_code")

# Save
output_file = PROCESSED_DIR / "fund_master_cleaned.csv"
df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nFUND MASTER CLEANING COMPLETED")
print("Final rows:", len(df))
print("Unique schemes:", df["amfi_code"].nunique())
print("Saved file:", output_file)
