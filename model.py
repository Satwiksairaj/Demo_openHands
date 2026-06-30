import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

class SalesPredictionModel:
    def __init__(self, data):
        self.data = data
        self.model = LinearRegression()

    def train_model(self):
        # Prepare the data for training
        self.data['date_ordinal'] = pd.to_datetime(self.data['date']).map(pd.Timestamp.toordinal)
        X = self.data[['date_ordinal']]
        y = self.data['predicted_price']

        # Split the data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Train the model
        self.model.fit(X_train, y_train)

        # Evaluate the model
        y_pred = self.model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        print(f"Model trained with Mean Squared Error: {mse}")

    def predict(self, future_dates):
        # Convert future dates to ordinal
        future_dates_ordinal = pd.to_datetime(future_dates).map(pd.Timestamp.toordinal).values.reshape(-1, 1)

        # Predict future sales
        predictions = self.model.predict(future_dates_ordinal)
        return predictions