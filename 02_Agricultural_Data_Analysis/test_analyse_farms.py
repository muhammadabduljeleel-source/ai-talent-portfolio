"""Unit tests for the agricultural data analysis project."""
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from analyse_farms import analyse_farms, load_data


class AgriculturalAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.sample = pd.DataFrame(
            [
                {
                    "farm_id": "Farm 1",
                    "crop": "Maize",
                    "area_hectares": 2.0,
                    "yield_kg_per_hectare": 3000,
                    "revenue_naira": 180000,
                    "cost_naira": 120000,
                },
                {
                    "farm_id": "Farm 2",
                    "crop": "Rice",
                    "area_hectares": 1.0,
                    "yield_kg_per_hectare": 2500,
                    "revenue_naira": 100000,
                    "cost_naira": 110000,
                },
            ]
        )

    def test_calculates_output_profit_and_margin(self):
        results, summary = analyse_farms(self.sample)
        maize = results.loc[results["crop"] == "Maize"].iloc[0]
        rice = results.loc[results["crop"] == "Rice"].iloc[0]

        self.assertEqual(maize["total_output_kg"], 6000)
        self.assertEqual(maize["profit_naira"], 60000)
        self.assertEqual(maize["profit_margin_pct"], 100 / 3)
        self.assertEqual(rice["profit_naira"], -10000)
        self.assertEqual(summary.loc["Maize", "farms"], 1)

    def test_rejects_zero_revenue(self):
        bad_data = self.sample.copy()
        bad_data.loc[0, "revenue_naira"] = 0

        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "farms.csv"
            bad_data.to_csv(file_path, index=False)
            with self.assertRaisesRegex(ValueError, "Revenue must be greater than zero"):
                load_data(file_path)

    def test_rejects_missing_required_column(self):
        bad_data = self.sample.drop(columns=["cost_naira"])

        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "farms.csv"
            bad_data.to_csv(file_path, index=False)
            with self.assertRaisesRegex(ValueError, "missing required columns"):
                load_data(file_path)


if __name__ == "__main__":
    unittest.main()
