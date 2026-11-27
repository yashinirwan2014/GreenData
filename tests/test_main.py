import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from main import add, report


class GreenDataTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.temp_dir.name) / "observations.csv"
        self.file_patch = patch("main.FILE", self.csv_path)
        self.file_patch.start()

    def tearDown(self):
        self.file_patch.stop()
        self.temp_dir.cleanup()

    def test_rainfall_summary(self):
        add("2026-01-01", "Garden", "rainfall", "12.5", "mm")
        add("2026-01-02", "Garden", "rainfall", "8.0", "mm")
        result = report("rainfall")
        self.assertEqual(result["count"], 2)
        self.assertEqual(result["average"], 10.25)
        self.assertEqual(result["units"], ["mm"])

    def test_mixed_units_are_summarised_separately(self):
        add("2026-01-01", "Garden", "reading", "10", "mm")
        add("2026-01-02", "Garden", "reading", "20", "cm")
        result = report("reading")
        self.assertEqual(result["count"], 2)
        self.assertIsNone(result["average"])
        self.assertEqual(result["by_unit"]["mm"]["average"], 10.0)
        self.assertEqual(result["by_unit"]["cm"]["average"], 20.0)

    def test_rejects_infinite_and_nan_values(self):
        for value in ("nan", "inf", "-inf"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    add("2026-01-01", "Garden", "rainfall", value, "mm")

    def test_rejects_negative_values(self):
        with self.assertRaises(ValueError):
            add("2026-01-01", "Garden", "rainfall", "-1", "mm")

    def test_empty_category_returns_none(self):
        self.assertIsNone(report("unknown"))


if __name__ == "__main__":
    unittest.main()
