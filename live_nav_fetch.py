
import requests
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Six mutual fund scheme codes
schemes = {
    125497: "HDFC_Top_100",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip"
}

BASE_URL = "https://api.mfapi.in/mf/"

for scheme_code, scheme_name in schemes.items():
    try:
        url = f"{BASE_URL}{scheme_code}"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        if result.get("status") != "SUCCESS" or not result.get("data"):
            print(f"No NAV data found for {scheme_name}")
            continue

        nav_data = pd.DataFrame(result["data"])

        nav_data["scheme_code"] = scheme_code
        nav_data["scheme_name"] = result["meta"].get(
            "scheme_name", scheme_name
        )
        nav_data["fund_house"] = result["meta"].get("fund_house")

        output_file = RAW_DIR / f"{scheme_name}_live_nav.csv"

        nav_data.to_csv(output_file, index=False)

        print(f"SUCCESS: {scheme_name}")
        print(f"Records: {len(nav_data)}")
        print(f"Saved: {output_file}")

    except requests.exceptions.RequestException as error:
        print(f"API error for {scheme_name}: {error}")

    except (ValueError, KeyError, TypeError) as error:
        print(f"Data processing error for {scheme_name}: {error}")

print("\nLIVE NAV FETCHING COMPLETED")
