"""Unit tests for the farm records manager."""
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import farm_manager


class FarmManagerTests(unittest.TestCase):
    def test_valid_record_is_normalised(self):
        record = {
            "date": "2026-12-15",
            "activity": "Egg sales",
            "category": "income",
            "amount_naira": "1250",
            "notes": "Market sales",
        }
        validated = farm_manager.validate_record(record)
        self.assertEqual(validated["amount_naira"], "1250.00")
        self.assertEqual(validated["date"], "2026-12-15")

    def test_rejects_invalid_date(self):
        record = {
            "date": "15/12/2026",
            "activity": "Egg sales",
            "category": "income",
            "amount_naira": "1250",
            "notes": "",
        }
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            farm_manager.validate_record(record)

    def test_rejects_non_positive_amount(self):
        record = {
            "date": "2026-12-15",
            "activity": "Feed purchase",
            "category": "expense",
            "amount_naira": "0",
            "notes": "",
        }
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            farm_manager.validate_record(record)

    def test_saves_and_loads_record(self):
        record = {
            "date": "2026-12-15",
            "activity": "Egg sales",
            "category": "income",
            "amount_naira": "1250.00",
            "notes": "",
        }
        with tempfile.TemporaryDirectory() as folder:
            test_file = Path(folder) / "records.csv"
            with patch.object(farm_manager, "FILE", test_file):
                farm_manager.save_record(record)
                self.assertEqual(farm_manager.load_records(), [record])


if __name__ == "__main__":
    unittest.main()
