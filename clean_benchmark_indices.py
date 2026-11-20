
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*10_benchmark_indices.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one Benchmark Indices CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert date
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# Convert index closing value
df["close_value"] = pd.to_numeric(
    df["close_value"],
    errors="coerce"
)

print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate date and index combinations
print(
    "\nDuplicate date-index records:",
    df.duplicated(subset=["date", "index_name"]).sum()
)

if df.isnull().any().any():
    raise ValueError("Missing or invalid values found.")

if df.duplicated(subset=["date", "index_name"]).any():
    raise ValueError("Duplicate date-index records found.")

if (df["close_value"] <= 0).any():
    raise ValueError("Index closing values must be positive.")

df = df.sort_values(["index_name", "date"])

output_file = PROCESSED_DIR / "benchmark_indices_cleaned.csv"

df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nBENCHMARK INDICES CLEANING COMPLETED")
print("Final rows:", len(df))
print("Unique indices:", df["index_name"].nunique())
print("Saved file:", output_file)
