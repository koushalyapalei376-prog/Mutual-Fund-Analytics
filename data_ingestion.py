
from pathlib import Path
import pandas as pd

# Project folder and raw data folder
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"

# Find all CSV files
csv_files = sorted(RAW_DIR.glob("*.csv"))

print("=" * 60)
print("MUTUAL FUND ANALYTICS - DATA INGESTION")
print("=" * 60)

print(f"\nTotal CSV files found: {len(csv_files)}")

if not csv_files:
    print("No CSV files found. Please check the data/raw folder.")
else:
    for file_path in csv_files:
        print("\n" + "=" * 60)
        print(f"FILE NAME: {file_path.name}")
        print("=" * 60)

        try:
            df = pd.read_csv(file_path, encoding="utf-8-sig")

            print("\n1. SHAPE (Rows, Columns):")
            print(df.shape)

            print("\n2. COLUMN DATA TYPES:")
            print(df.dtypes)

            print("\n3. FIRST 5 ROWS:")
            print(df.head())

            print("\n4. MISSING VALUES:")
            print(df.isnull().sum())

            print("\n5. DUPLICATE ROWS:")
            print(df.duplicated().sum())

        except Exception as error:
            print(f"Error reading this file: {error}")

print("\n" + "=" * 60)
print("DATA INGESTION CHECK COMPLETED")
print("=" * 60)
