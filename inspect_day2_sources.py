
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Select only the 10 original datasets
# Exclude the 6 live NAV API files
csv_files = sorted(
    file for file in RAW_DIR.glob("*.csv")
    if not file.name.endswith("_live_nav.csv")
)

report_lines = []

print("=" * 65)
print("DAY 2 - SOURCE DATASET INSPECTION")
print("=" * 65)

print("\nTotal original CSV files:", len(csv_files))

for file in csv_files:
    df = pd.read_csv(file)

    lines = [
        "\n" + "=" * 65,
        f"FILE: {file.name}",
        "=" * 65,
        f"Rows: {df.shape[0]}",
        f"Columns: {df.shape[1]}",
        f"Column names: {df.columns.tolist()}",
        "\nData types:",
        df.dtypes.to_string(),
        "\nMissing values:",
        df.isnull().sum().to_string(),
        f"\nDuplicate rows: {df.duplicated().sum()}",
        "\nFirst 3 rows:",
        df.head(3).to_string()
    ]

    report_lines.extend(lines)

    print("\n" + "-" * 65)
    print("FILE:", file.name)
    print("Shape:", df.shape)
    print("Duplicate rows:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())
    print("Columns:", df.columns.tolist())

# Save inspection report
report_file = REPORT_DIR / "day2_source_inspection.txt"

report_file.write_text(
    "\n".join(report_lines),
    encoding="utf-8"
)

print("\n" + "=" * 65)
print("INSPECTION COMPLETED")
print("Original datasets inspected:", len(csv_files))
print("Report saved:", report_file)
print("=" * 65)
