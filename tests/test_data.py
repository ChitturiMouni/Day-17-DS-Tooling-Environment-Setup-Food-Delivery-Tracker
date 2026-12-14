import unittest
import pandas as pd
from food_delivery_tracker.data import generate_orders, validate_orders

class DataTests(unittest.TestCase):
    def test_generate_requested_record_count(self):
        self.assertEqual(len(generate_orders(25000)), 25000)
    def test_reproducible_generation(self):
        pd.testing.assert_frame_equal(generate_orders(20, 7), generate_orders(20, 7))
    def test_reject_zero_records(self):
        with self.assertRaises(ValueError):
            generate_orders(0)
    def test_reject_missing_column(self):
        with self.assertRaises(ValueError):
            validate_orders(pd.DataFrame({"order_id": ["A"]}))
    def test_reject_duplicate_ids(self):
        df = generate_orders(3)
        df.loc[1, "order_id"] = df.loc[0, "order_id"]
        with self.assertRaises(ValueError):
            validate_orders(df)
    def test_reject_invalid_rating(self):
        df = generate_orders(3)
        df.loc[0, "courier_rating"] = 8
        with self.assertRaises(ValueError):
            validate_orders(df)
    def test_valid_dataset(self):
        self.assertEqual(len(validate_orders(generate_orders(10))), 10)

if __name__ == "__main__":
    unittest.main()
