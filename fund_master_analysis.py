
import pandas as pd
from pathlib import Path

# Locate the project folder
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"

# Find the original Fund Master CSV
files = list(RAW_DIR.glob("*01_fund_master.csv"))

if not files:
    raise FileNotFoundError("01_fund_master.csv not found in data/raw")

df = pd.read_csv(files[0])

print("\n========== FUND MASTER ANALYSIS ==========")

# 1. Total schemes
print("\n1. TOTAL SCHEMES:")
print(df.shape[0])

# 2. Fund houses
print("\n2. UNIQUE FUND HOUSES:")
print(df["fund_house"].dropna().unique())
print("Total fund houses:", df["fund_house"].nunique())

# 3. Categories
print("\n3. FUND CATEGORIES:")
print(df["category"].dropna().unique())

# 4. Subcategories, if available
print("\n4. SUBCATEGORIES:")
if "sub_category" in df.columns:
    print(df["sub_category"].dropna().unique())
else:
    print("No sub_category column found in this dataset.")

# 5. Risk categories
print("\n5. RISK CATEGORIES:")
print(df["risk_category"].dropna().unique())
print("Total risk categories:", df["risk_category"].nunique())

# 6. AMFI scheme codes
print("\n6. AMFI SCHEME CODE:")
print("Unique scheme codes:", df["amfi_code"].nunique())
print("Duplicate scheme codes:", df["amfi_code"].duplicated().sum())
print("Data type:", df["amfi_code"].dtype)

print("\n========== ANALYSIS COMPLETED ==========")
