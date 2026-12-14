import unittest
from food_delivery_tracker.data import generate_orders, validate_orders
from food_delivery_tracker.analysis import analyze_orders

class AnalysisTests(unittest.TestCase):
    def test_metrics_and_summary(self):
        metrics, summary = analyze_orders(validate_orders(generate_orders(500)))
        self.assertEqual(metrics["records"], 500)
        self.assertIn("mae_minutes", metrics)
        self.assertGreaterEqual(len(summary), 1)
    def test_invalid_test_split(self):
        with self.assertRaises(ValueError):
            analyze_orders(generate_orders(50), test_size=1)

if __name__ == "__main__":
    unittest.main()
