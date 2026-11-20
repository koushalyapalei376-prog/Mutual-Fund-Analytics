
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

files = list(RAW_DIR.glob("*07_scheme_performance.csv"))

if len(files) != 1:
    raise FileNotFoundError("Expected exactly one Scheme Performance CSV.")

df = pd.read_csv(files[0])

print("Original rows:", len(df))

# Return and performance columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

# Convert performance columns to numeric
for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Check missing numeric values
invalid_numeric = df[numeric_columns].isna().sum()

print("\nInvalid numeric values:")
print(invalid_numeric)

# Expense ratio validation: expected 0.1% to 2.5%
invalid_expense = (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
)

# Flag unusual return values for review.
# These are review flags, not automatic deletions.
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

anomaly_flags = pd.Series(False, index=df.index)

for col in return_columns:
    anomaly_flags |= (df[col] < -100) | (df[col] > 200)

df["return_anomaly_flag"] = anomaly_flags

print("\nExpense ratios outside 0.1% to 2.5%:", invalid_expense.sum())
print("Rows flagged for unusual returns:", anomaly_flags.sum())

# Save review report for expense ratio issues
expense_report = df.loc[invalid_expense].copy()
expense_report.to_csv(
    REPORT_DIR / "expense_ratio_validation.csv",
    index=False
)

# Stop if numeric conversion failed
if invalid_numeric.sum() > 0:
    raise ValueError("Some performance values are not numeric.")

if invalid_expense.sum() > 0:
    raise ValueError("Some expense ratios are outside the expected range. Review report.")

# Save cleaned dataset
output_file = PROCESSED_DIR / "scheme_performance_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nSCHEME PERFORMANCE CLEANING COMPLETED")
print("Final rows:", len(df))
print("Anomaly flags:", df["return_anomaly_flag"].sum())
print("Saved file:", output_file)
