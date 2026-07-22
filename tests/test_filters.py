import unittest
import pandas as pd
from filters import PredictionFilters

class TestPredictionFilters(unittest.TestCase):

    def setUp(self):
        # Set up a sample DataFrame for testing
        self.sample_data = pd.DataFrame({
            'date': pd.to_datetime(['2023-12-01', '2023-12-02', '2023-12-03', '2023-12-04']),
            'product_category': ['Electronics', 'Clothing', 'Electronics', 'Clothing'],
            'region': ['North', 'South', 'North', 'South'],
            'predicted_sales': [250, 260, 270, 280]
        })
        self.filters = PredictionFilters(self.sample_data)

    def test_filter_by_date_range(self):
        # Test filtering by date range
        filtered_df = self.filters.filter_by_date_range('2023-12-01', '2023-12-02')
        expected_dates = pd.to_datetime(['2023-12-01', '2023-12-02'])
        self.assertTrue((filtered_df['date'].isin(expected_dates)).all(), "Date range filter failed")

    def test_filter_by_product_category(self):
        # Test filtering by product category
        filtered_df = self.filters.filter_by_product_category('Electronics')
        expected_categories = ['Electronics', 'Electronics']
        self.assertTrue((filtered_df['product_category'] == expected_categories).all(), "Product category filter failed")

    def test_filter_by_region(self):
        # Test filtering by region
        filtered_df = self.filters.filter_by_region('North')
        expected_regions = ['North', 'North']
        self.assertTrue((filtered_df['region'] == expected_regions).all(), "Region filter failed")

    def test_apply_filters(self):
        # Test applying multiple filters
        filtered_df = self.filters.apply_filters(start_date='2023-12-01', end_date='2023-12-03', category='Electronics', region='North')
        expected_data = pd.DataFrame({
            'date': pd.to_datetime(['2023-12-01', '2023-12-03']),
            'product_category': ['Electronics', 'Electronics'],
            'region': ['North', 'North'],
            'predicted_sales': [250, 270]
        })
        pd.testing.assert_frame_equal(filtered_df.reset_index(drop=True), expected_data, "Applying multiple filters failed")

if __name__ == "__main__":
    unittest.main()