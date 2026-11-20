
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Find original transaction file
files = list(RAW_DIR.glob("*08_investor_transactions.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected exactly one Investor Transactions CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.lower()
)

transaction_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "redemption": "Redemption"
}

df["transaction_type"] = df["transaction_type"].map(
    transaction_mapping
)

# Convert transaction date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

# Convert amount to numeric
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

# Standardize KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .astype(str)
    .str.strip()
    .str.title()
)

# Remove exact duplicate records
df = df.drop_duplicates()

# Validate records
invalid_dates = df["transaction_date"].isna().sum()
invalid_amounts = (df["amount_inr"].isna() | (df["amount_inr"] <= 0)).sum()
invalid_types = df["transaction_type"].isna().sum()

valid_kyc_values = ["Verified", "Pending", "Rejected"]
invalid_kyc = (~df["kyc_status"].isin(valid_kyc_values)).sum()

print("Invalid transaction dates:", invalid_dates)
print("Invalid transaction amounts:", invalid_amounts)
print("Invalid transaction types:", invalid_types)
print("Invalid KYC statuses:", invalid_kyc)

if invalid_dates or invalid_amounts or invalid_types or invalid_kyc:
    raise ValueError(
        "Transaction validation failed. Review the invalid records."
    )

# Sort by date
df = df.sort_values(
    ["transaction_date", "investor_id"]
)

# Save cleaned dataset
output_file = PROCESSED_DIR / "investor_transactions_cleaned.csv"
df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nTRANSACTION CLEANING COMPLETED")
print("Final rows:", len(df))
print("Transaction types:", df["transaction_type"].unique())
print("KYC statuses:", df["kyc_status"].unique())
print("Saved file:", output_file)
