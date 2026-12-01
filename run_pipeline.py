
import subprocess
import sys
import shutil
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bluestock_mf.db"

# All 10 cleaning scripts
CLEANING_SCRIPTS = [
    "clean_fund_master.py",
    "clean_nav_history.py",
    "clean_aum.py",
    "clean_monthly_sip.py",
    "clean_category_inflows.py",
    "clean_industry_folios.py",
    "clean_investor_transactions.py",
    "clean_scheme_performance.py",
    "clean_portfolio_holdings.py",
    "clean_benchmark_indices.py"
]

# Expected cleaned files
PROCESSED_FILES = [
    "fund_master_cleaned.csv",
    "nav_history_cleaned.csv",
    "aum_by_fund_house_cleaned.csv",
    "monthly_sip_inflows_cleaned.csv",
    "category_inflows_cleaned.csv",
    "industry_folio_count_cleaned.csv",
    "investor_transactions_cleaned.csv",
    "scheme_performance_cleaned.csv",
    "portfolio_holdings_cleaned.csv",
    "benchmark_indices_cleaned.csv"
]


def run_script(script_name):
    print("\n" + "=" * 60)
    print("RUNNING:", script_name)
    print("=" * 60)

    subprocess.run(
        [sys.executable, str(BASE_DIR / script_name)],
        cwd=BASE_DIR,
        check=True
    )

    print("\nCOMPLETED:", script_name)


def main():
    backup_path = None

    try:
        print("=" * 60)
        print("MUTUAL FUND ANALYTICS - AUTOMATED PIPELINE")
        print("=" * 60)

        # Step 1: Check raw data
        run_script("data_ingestion.py")

        # Step 2: Clean all datasets
        for script in CLEANING_SCRIPTS:
            run_script(script)

        # Step 3: Verify processed files
        processed_dir = BASE_DIR / "data" / "processed"

        missing_files = [
            filename for filename in PROCESSED_FILES
            if not (processed_dir / filename).exists()
        ]

        if missing_files:
            raise FileNotFoundError(
                f"Missing processed files: {missing_files}"
            )

        print("\nAll 10 cleaned files are available.")

        # Step 4: Data quality validation
        run_script("data_quality_check.py")

        # Step 5: Back up existing database
        if DB_PATH.exists():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = BASE_DIR / (
                f"bluestock_mf_backup_{timestamp}.db"
            )

            shutil.copy2(DB_PATH, backup_path)
            print("\nDatabase backup created:", backup_path.name)

        # Step 6: Remove old database before rebuilding
        if DB_PATH.exists():
            DB_PATH.unlink()

        # Step 7: Load fresh database
        run_script("load_database.py")

        # Step 8: Execute SQL verification queries
        run_script("run_queries.py")

        print("\n" + "=" * 60)
        print("PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 60)

        if backup_path:
            print("Previous database backup:", backup_path.name)


    except Exception as error:
        print("\nPIPELINE FAILED!")
        print("Error:", error)

        # Restore only if a valid backup was created
        if backup_path and backup_path.exists():
            if DB_PATH.exists():
                DB_PATH.unlink()

            shutil.copy2(backup_path, DB_PATH)
            print("Previous database restored successfully.")
        else:
            print("Existing database was not modified.")

        sys.exit(1)


if __name__ == "__main__":
    main()
