import pandas as pd

class PredictionFilters:
    def __init__(self, data):
        self.data = data

    def filter_by_date_range(self, start_date, end_date):
        """
        Filter the data by a date range.

        :param start_date: Start date as a string in 'YYYY-MM-DD' format.
        :param end_date: End date as a string in 'YYYY-MM-DD' format.
        :return: Filtered DataFrame.
        """
        start_date = pd.to_datetime(start_date)
        end_date = pd.to_datetime(end_date)
        return self.data[(self.data['date'] >= start_date) & (self.data['date'] <= end_date)]

    def filter_by_product_category(self, category):
        """
        Filter the data by product category.

        :param category: Product category as a string.
        :return: Filtered DataFrame.
        """
        return self.data[self.data['product_category'] == category]

    def filter_by_region(self, region):
        """
        Filter the data by region.

        :param region: Region as a string.
        :return: Filtered DataFrame.
        """
        return self.data[self.data['region'] == region]

    def apply_filters(self, start_date=None, end_date=None, category=None, region=None):
        """
        Apply multiple filters to the data.

        :param start_date: Start date as a string in 'YYYY-MM-DD' format.
        :param end_date: End date as a string in 'YYYY-MM-DD' format.
        :param category: Product category as a string.
        :param region: Region as a string.
        :return: Filtered DataFrame.
        """
        filtered_data = self.data

        if start_date and end_date:
            filtered_data = self.filter_by_date_range(start_date, end_date)

        if category:
            filtered_data = self.filter_by_product_category(category)

        if region:
            filtered_data = self.filter_by_region(region)

        return filtered_data