
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*04_monthly_sip_inflows.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one Monthly SIP Inflows CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert month into date format
df["month"] = pd.to_datetime(
    df["month"],
    errors="coerce"
)

# Convert numeric columns
numeric_cols = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate months
print(
    "\nDuplicate months:",
    df.duplicated(subset=["month"]).sum()
)

# Validate required numeric values
required_cols = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

if df["month"].isnull().any():
    raise ValueError("Invalid month values found.")

if df[required_cols].isnull().any().any():
    raise ValueError("Missing required SIP values found.")

if (df[required_cols] < 0).any().any():
    raise ValueError("Negative SIP values found.")

if df.duplicated(subset=["month"]).any():
    raise ValueError("Duplicate months found.")

# Keep missing YoY growth values as missing.
# They are not automatically filled with zero.

df = df.sort_values("month")

output_file = PROCESSED_DIR / "monthly_sip_inflows_cleaned.csv"

df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nMONTHLY SIP CLEANING COMPLETED")
print("Final rows:", len(df))
print("Missing YoY growth values:", df["yoy_growth_pct"].isnull().sum())
print("Saved file:", output_file)
