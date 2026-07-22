import unittest
import time
from tkinter import Tk
from dashboard import StockDashboard

class TestStockDashboard(unittest.TestCase):

    def setUp(self):
        # Set up the Tkinter root and StockDashboard instance
        self.root = Tk()
        self.dashboard = StockDashboard(self.root)

    def tearDown(self):
        # Destroy the Tkinter root after each test
        self.root.destroy()

    def test_dashboard_load_time(self):
        # Test that the dashboard loads within 3 seconds
        start_time = time.time()
        self.dashboard.create_widgets()
        end_time = time.time()
        load_time = end_time - start_time
        self.assertLessEqual(load_time, 3, "Dashboard took too long to load")

    def test_apply_filters(self):
        # Test that applying filters displays the correct prediction
        self.dashboard.stock_symbol_entry.insert(0, "AAPL")
        self.dashboard.date_range_entry.insert(0, "2023-12-01 to 2023-12-31")
        self.dashboard.apply_filters()

        expected_output = "Predictions for AAPL from 2023-12-01 to 2023-12-31:\n\n- Placeholder data"
        actual_output = self.dashboard.results_text.get(1.0, "end-1c")
        self.assertEqual(actual_output, expected_output, "Prediction output is incorrect")

if __name__ == "__main__":
    unittest.main()