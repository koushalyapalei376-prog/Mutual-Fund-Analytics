
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
fund_master = pd.read_csv(
    next(RAW_DIR.glob("*01_fund_master.csv"))
)

nav_history = pd.read_csv(
    next(RAW_DIR.glob("*02_nav_history.csv"))
)

# Convert scheme codes to numeric values
fund_master["amfi_code"] = pd.to_numeric(
    fund_master["amfi_code"], errors="coerce"
)

nav_history["amfi_code"] = pd.to_numeric(
    nav_history["amfi_code"], errors="coerce"
)

# Get unique scheme codes
master_codes = set(fund_master["amfi_code"].dropna().unique())
nav_codes = set(nav_history["amfi_code"].dropna().unique())

# Compare codes
matching_codes = master_codes.intersection(nav_codes)
missing_codes = master_codes.difference(nav_codes)
extra_codes = nav_codes.difference(master_codes)

# Calculate data quality information
total_master = len(master_codes)
total_nav = len(nav_codes)

print("\n========== DATA QUALITY REPORT ==========")

print("\n1. FUND MASTER:")
print("Total rows:", len(fund_master))
print("Unique scheme codes:", total_master)

print("\n2. NAV HISTORY:")
print("Total rows:", len(nav_history))
print("Unique scheme codes:", total_nav)

print("\n3. SCHEME CODE VALIDATION:")
print("Matching scheme codes:", len(matching_codes))
print("Missing from NAV History:", len(missing_codes))
print("Extra in NAV History:", len(extra_codes))

print("\n4. MISSING SCHEME CODES:")
print(missing_codes if missing_codes else "None")

print("\n5. EXTRA SCHEME CODES:")
print(extra_codes if extra_codes else "None")

# Save report
report = pd.DataFrame({
    "Metric": [
        "Fund Master rows",
        "Fund Master unique codes",
        "NAV History rows",
        "NAV History unique codes",
        "Matching scheme codes",
        "Missing scheme codes",
        "Extra scheme codes"
    ],
    "Value": [
        len(fund_master),
        total_master,
        len(nav_history),
        total_nav,
        len(matching_codes),
        len(missing_codes),
        len(extra_codes)
    ]
})

report_file = REPORT_DIR / "data_quality_summary.csv"
report.to_csv(report_file, index=False)

print("\nReport saved at:", report_file)
print("\n========== VALIDATION COMPLETED ==========")
