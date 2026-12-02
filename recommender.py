import pandas as pd
import numpy as np

# Load NAV and fund master data
nav_df = pd.read_csv("data/processed/nav_history_cleaned.csv")
fund_df = pd.read_csv("data/processed/fund_master_cleaned.csv")

nav_df["date"] = pd.to_datetime(nav_df["date"])
nav_df = nav_df.sort_values(["amfi_code", "date"])

# Calculate daily returns
nav_df["daily_return"] = (
    nav_df.groupby("amfi_code")["nav"].pct_change(fill_method=None) * 100
)

# Calculate Sharpe ratio
returns_df = nav_df.dropna(subset=["daily_return"])

sharpe_results = []

for code, group in returns_df.groupby("amfi_code"):
    avg_return = group["daily_return"].mean()
    std_return = group["daily_return"].std()

    sharpe = (
        avg_return / std_return * np.sqrt(252)
        if std_return != 0 else np.nan
    )

    sharpe_results.append({
        "amfi_code": code,
        "sharpe_ratio": sharpe
    })

sharpe_df = pd.DataFrame(sharpe_results).merge(
    fund_df[["amfi_code", "scheme_name", "risk_category"]],
    on="amfi_code",
    how="left"
)

risk_mapping = {
    "Low": ["Low"],
    "Moderate": ["Moderate"],
    "High": ["High", "Moderately High", "Very High"]
}

def recommend_funds(risk_appetite):
    if risk_appetite not in risk_mapping:
        print("Choose Low, Moderate, or High.")
        return

    recommendations = sharpe_df[
        sharpe_df["risk_category"].isin(risk_mapping[risk_appetite])
    ]

    return recommendations.sort_values(
        "sharpe_ratio", ascending=False
    ).head(3)[
        ["scheme_name", "risk_category", "sharpe_ratio"]
    ]

if __name__ == "__main__":
    appetite = input("Enter risk appetite (Low/Moderate/High): ")
    print(recommend_funds(appetite))
