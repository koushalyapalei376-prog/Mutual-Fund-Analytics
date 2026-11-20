
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Find original NAV History file
files = list(RAW_DIR.glob("*02_nav_history.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected exactly one original NAV History CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert columns to correct data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Remove rows with invalid scheme codes or dates
df = df.dropna(subset=["amfi_code", "date"])

# Sort by scheme and date
df = df.sort_values(["amfi_code", "date"])

# Remove duplicate scheme-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Fill missing NAV values within each scheme only
missing_before = df["nav"].isna().sum()

df["nav"] = df.groupby("amfi_code")["nav"].ffill()

missing_after = df["nav"].isna().sum()

# Validate NAV values
invalid_nav = (df["nav"] <= 0).sum()

print("Missing NAV before filling:", missing_before)
print("Missing NAV after filling:", missing_after)
print("Invalid NAV values (zero or negative):", invalid_nav)

if missing_after > 0 or invalid_nav > 0:
    raise ValueError(
        "NAV validation failed. Check missing or invalid NAV values."
    )

# Save cleaned file
output_file = PROCESSED_DIR / "nav_history_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nNAV CLEANING COMPLETED")
print("Final rows:", len(df))
print("Saved file:", output_file)
print("Final columns:", df.columns.tolist())
