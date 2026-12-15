"""
Agricultural Data Analysis
Author: Muhammad Abduljeleel Shinaola
Dataset: synthetic demonstration data; not real farm survey data.
Run: python analyse_farms.py
"""
import pandas as pd

df = pd.read_csv("sample_farm_data.csv")

# Basic validation
required = {"crop", "area_hectares", "yield_kg_per_hectare",
            "revenue_naira", "cost_naira"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {missing}")

# Derive farm-level indicators
df["total_output_kg"] = df["area_hectares"] * df["yield_kg_per_hectare"]
df["profit_naira"] = df["revenue_naira"] - df["cost_naira"]
df["profit_margin_pct"] = (
    df["profit_naira"] / df["revenue_naira"] * 100
)

print("\nFARM-LEVEL RESULTS")
print(df[["farm_id", "crop", "total_output_kg",
          "profit_naira", "profit_margin_pct"]].to_string(index=False))

# Aggregate by crop
summary = df.groupby("crop").agg(
    farms=("farm_id", "count"),
    average_revenue=("revenue_naira", "mean"),
    average_cost=("cost_naira", "mean"),
    average_profit=("profit_naira", "mean"),
    average_yield=("yield_kg_per_hectare", "mean"),
    average_profit_margin=("profit_margin_pct", "mean")
).round(2)

print("\nCROP-LEVEL SUMMARY")
print(summary.to_string())

print("\nINTERPRETATION")
best_margin = summary["average_profit_margin"].idxmax()
highest_yield = summary["average_yield"].idxmax()
print(f"Highest average profit margin in this sample: {best_margin}")
print(f"Highest average yield per hectare in this sample: {highest_yield}")
print("These are descriptive results from synthetic data, not generalisable findings.")
