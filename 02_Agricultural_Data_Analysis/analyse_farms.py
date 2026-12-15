"""
Agricultural Data Analysis
Author: Muhammad Abduljeleel Shinaola

The accompanying CSV contains synthetic demonstration data, not real farm
survey observations.

Run from this directory:
    python analyse_farms.py
"""
import pandas as pd

DATA_FILE = "sample_farm_data.csv"

required_columns = {
    "farm_id",
    "crop",
    "area_hectares",
    "yield_kg_per_hectare",
    "revenue_naira",
    "cost_naira",
}


def main():
    df = pd.read_csv(DATA_FILE)

    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    if (df["revenue_naira"] <= 0).any():
        raise ValueError("Revenue must be greater than zero to calculate profit margin.")

    df["total_output_kg"] = (
        df["area_hectares"] * df["yield_kg_per_hectare"]
    )
    df["profit_naira"] = df["revenue_naira"] - df["cost_naira"]
    df["profit_margin_pct"] = (
        df["profit_naira"] / df["revenue_naira"] * 100
    )

    print("\nFARM-LEVEL RESULTS")
    print(
        df[
            [
                "farm_id",
                "crop",
                "total_output_kg",
                "profit_naira",
                "profit_margin_pct",
            ]
        ].round(2).to_string(index=False)
    )

    summary = df.groupby("crop").agg(
        farms=("farm_id", "count"),
        average_revenue_naira=("revenue_naira", "mean"),
        average_cost_naira=("cost_naira", "mean"),
        average_profit_naira=("profit_naira", "mean"),
        average_yield_kg_per_hectare=("yield_kg_per_hectare", "mean"),
        average_profit_margin_pct=("profit_margin_pct", "mean"),
    ).round(2)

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
