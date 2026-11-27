import unittest
from main import report

class GreenDataTests(unittest.TestCase):
    def test_rainfall_summary(self):
        result = report("rainfall")
        self.assertEqual(result["count"], 2)
        self.assertEqual(result["average"], 10.25)

if __name__ == "__main__":
    unittest.main()
