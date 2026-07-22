import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

class SalesPredictor:
    def __init__(self, historical_data):
        self.historical_data = historical_data
        self.model = None

    def preprocess_data(self):
        # Assuming historical_data is a DataFrame with 'date' and 'sales' columns
        self.historical_data['date'] = pd.to_datetime(self.historical_data['date'])
        self.historical_data['day_of_year'] = self.historical_data['date'].dt.dayofyear
        X = self.historical_data[['day_of_year']]
        y = self.historical_data['sales']
        return X, y

    def train_model(self):
        X, y = self.preprocess_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        self.model = LinearRegression()
        self.model.fit(X_train, y_train)
        predictions = self.model.predict(X_test)
        mse = mean_squared_error(y_test, predictions)
        print(f"Model trained with Mean Squared Error: {mse}")

    def predict_sales(self, future_dates):
        if self.model is None:
            raise Exception("Model is not trained yet.")
        
        future_dates = pd.to_datetime(future_dates)
        future_days_of_year = future_dates.dayofyear
        future_X = np.array(future_days_of_year).reshape(-1, 1)
        predictions = self.model.predict(future_X)
        return predictions

# Example usage:
# historical_data = pd.DataFrame({
#     'date': ['2023-01-01', '2023-01-02', '2023-01-03', ...],
#     'sales': [200, 220, 210, ...]
# })
# predictor = SalesPredictor(historical_data)
# predictor.train_model()
# future_dates = ['2023-12-01', '2023-12-02', '2023-12-03']
# predictions = predictor.predict_sales(future_dates)
# print(predictions)