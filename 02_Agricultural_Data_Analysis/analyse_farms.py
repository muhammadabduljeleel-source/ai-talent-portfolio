"""
Agricultural Data Analysis
Author: Muhammad Abduljeleel Shinaola

The accompanying CSV contains synthetic demonstration data, not real farm
survey observations.

Run from this directory or any other directory:
    python path/to/analyse_farms.py
"""
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).with_name("sample_farm_data.csv")

REQUIRED_COLUMNS = {
    "farm_id",
    "crop",
    "area_hectares",
    "yield_kg_per_hectare",
    "revenue_naira",
    "cost_naira",
}
NUMERIC_COLUMNS = [
    "area_hectares",
    "yield_kg_per_hectare",
    "revenue_naira",
    "cost_naira",
]


def load_data(file_path=DATA_FILE):
    """Load the farm dataset and validate its required fields."""
    df = pd.read_csv(file_path)

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="raise")

    if df[["area_hectares", "yield_kg_per_hectare"]].lt(0).any().any():
        raise ValueError("Farm area and yield cannot be negative.")

    if df[["revenue_naira", "cost_naira"]].lt(0).any().any():
        raise ValueError("Revenue and cost cannot be negative.")

    if df["revenue_naira"].eq(0).any():
        raise ValueError("Revenue must be greater than zero to calculate profit margin.")

    if df.empty:
        raise ValueError("The dataset contains no farm records.")

    return df


def analyse_farms(df):
    """Return farm-level results and a crop-level descriptive summary."""
    results = df.copy()
    results["total_output_kg"] = (
        results["area_hectares"] * results["yield_kg_per_hectare"]
    )
    results["profit_naira"] = results["revenue_naira"] - results["cost_naira"]
    results["profit_margin_pct"] = (
        results["profit_naira"] / results["revenue_naira"] * 100
    )

    summary = results.groupby("crop").agg(
        farms=("farm_id", "count"),
        average_revenue_naira=("revenue_naira", "mean"),
        average_cost_naira=("cost_naira", "mean"),
        average_profit_naira=("profit_naira", "mean"),
        average_yield_kg_per_hectare=("yield_kg_per_hectare", "mean"),
        average_profit_margin_pct=("profit_margin_pct", "mean"),
    ).round(2)

    return results, summary


def main():
    df = load_data()
    results, summary = analyse_farms(df)

    print("\nFARM-LEVEL RESULTS")
    columns = [
        "farm_id",
        "crop",
        "total_output_kg",
        "profit_naira",
        "profit_margin_pct",
    ]
    print(results[columns].round(2).to_string(index=False))

    print("\nCROP-LEVEL SUMMARY")
    print(summary.to_string())

    best_margin = summary["average_profit_margin_pct"].idxmax()
    highest_yield = summary["average_yield_kg_per_hectare"].idxmax()

    print("\nINTERPRETATION")
    print(f"Highest average profit margin in this sample: {best_margin}")
    print(f"Highest average yield per hectare in this sample: {highest_yield}")
    print(
        "These are descriptive results from synthetic data and are not "
        "generalisable agricultural findings."
    )


if __name__ == "__main__":
    main()
