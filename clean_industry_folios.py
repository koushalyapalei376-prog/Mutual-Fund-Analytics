
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*06_industry_folio_count.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one Industry Folio Count CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert month
df["month"] = pd.to_datetime(
    df["month"],
    errors="coerce"
)

# Convert folio columns to numeric
numeric_cols = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate months:", df.duplicated(subset=["month"]).sum())

if df.isnull().any().any():
    raise ValueError("Missing or invalid values found.")

if df.duplicated(subset=["month"]).any():
    raise ValueError("Duplicate months found.")

if (df[numeric_cols] < 0).any().any():
    raise ValueError("Negative folio counts found.")

df = df.sort_values("month")

output_file = PROCESSED_DIR / "industry_folio_count_cleaned.csv"

df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nINDUSTRY FOLIO CLEANING COMPLETED")
print("Final rows:", len(df))
print("Saved file:", output_file)
