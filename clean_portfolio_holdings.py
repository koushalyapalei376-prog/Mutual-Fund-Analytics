
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*09_portfolio_holdings.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one Portfolio Holdings CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert portfolio date
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"],
    errors="coerce"
)

# Convert numeric columns
numeric_cols = [
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate holding records
duplicate_cols = [
    "amfi_code",
    "stock_symbol",
    "portfolio_date"
]

print(
    "\nDuplicate holding records:",
    df.duplicated(subset=duplicate_cols).sum()
)

if df.isnull().any().any():
    raise ValueError("Missing or invalid values found.")

if df.duplicated(subset=duplicate_cols).any():
    raise ValueError("Duplicate holding records found.")

# Validate numeric values
if ((df["weight_pct"] < 0) | (df["weight_pct"] > 100)).any():
    raise ValueError("Invalid portfolio weight found.")

if (df["market_value_cr"] <= 0).any():
    raise ValueError("Invalid market value found.")

if (df["current_price_inr"] <= 0).any():
    raise ValueError("Invalid current price found.")

df = df.sort_values(
    ["amfi_code", "portfolio_date", "stock_symbol"]
)

output_file = PROCESSED_DIR / "portfolio_holdings_cleaned.csv"

df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nPORTFOLIO HOLDINGS CLEANING COMPLETED")
print("Final rows:", len(df))
print("Unique schemes:", df["amfi_code"].nunique())
print("Saved file:", output_file)
