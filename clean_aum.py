
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*03_aum_by_fund_house.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected one AUM CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Convert numeric columns
numeric_cols = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove duplicate fund house and date combinations
df = df.drop_duplicates(
    subset=["date", "fund_house"],
    keep="last"
)

print("\nMissing values:")
print(df.isnull().sum())

print("\nInvalid AUM values:", (df["aum_crore"] <= 0).sum())
print("Invalid scheme counts:", (df["num_schemes"] <= 0).sum())

if df.isnull().any().any():
    raise ValueError("Missing or invalid values found.")

if (df["aum_crore"] <= 0).any():
    raise ValueError("AUM must be positive.")

if (df["num_schemes"] <= 0).any():
    raise ValueError("Scheme count must be positive.")

df = df.sort_values(["date", "fund_house"])

output_file = PROCESSED_DIR / "aum_by_fund_house_cleaned.csv"
df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nAUM CLEANING COMPLETED")
print("Final rows:", len(df))
print("Unique fund houses:", df["fund_house"].nunique())
print("Saved file:", output_file)
