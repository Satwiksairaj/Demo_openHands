import unittest
import pandas as pd
from datetime import timedelta
from models import SalesPredictionModel

class TestSalesPredictionModel(unittest.TestCase):

    def setUp(self):
        # Set up a sample DataFrame for testing
        self.sample_data = pd.DataFrame({
            'date': pd.to_datetime(['2023-09-01', '2023-09-02', '2023-09-03', '2023-09-04']),
            'predicted_price': [150, 152, 154, 156]
        })
        self.model = SalesPredictionModel(self.sample_data)
        self.model.train_model()

    def test_predict_next_quarter(self):
        # Test prediction accuracy for the next quarter
        future_dates = pd.date_range(start='2023-12-01', periods=90, freq='D')
        predictions = self.model.predict(future_dates)

        # Check that predictions are returned for each future date
        self.assertEqual(len(predictions), len(future_dates), "Number of predictions does not match number of future dates")

        # Check that predictions are reasonable (e.g., not NaN or infinite)
        self.assertTrue(pd.Series(predictions).notna().all(), "Predictions contain NaN values")
        self.assertTrue((pd.Series(predictions) < float('inf')).all(), "Predictions contain infinite values")

if __name__ == "__main__":
    unittest.main()