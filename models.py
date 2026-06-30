import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

class SalesPredictionModel:
    def __init__(self, data):
        self.data = data
        self.model = LinearRegression()
        self.trained = False

    def preprocess_data(self):
        # Convert dates to ordinal for regression
        self.data['date_ordinal'] = self.data['date'].apply(lambda x: x.toordinal())
        X = self.data[['date_ordinal']]
        y = self.data['predicted_price']
        return X, y

    def train_model(self):
        X, y = self.preprocess_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        self.model.fit(X_train, y_train)
        self.trained = True
        predictions = self.model.predict(X_test)
        mse = mean_squared_error(y_test, predictions)
        print(f"Model trained with Mean Squared Error: {mse}")

    def predict(self, future_dates):
        if not self.trained:
            raise Exception("Model must be trained before making predictions.")
        
        future_dates_ordinal = [date.toordinal() for date in future_dates]
        future_data = pd.DataFrame({'date_ordinal': future_dates_ordinal})
        predictions = self.model.predict(future_data)
        return predictions

# Example usage:
# data = pd.DataFrame({
#     'date': pd.to_datetime(['2023-12-01', '2023-12-02', '2023-12-03', '2023-12-04']),
#     'predicted_price': [150, 152, 1800, 1820]
# })
# model = SalesPredictionModel(data)
# model.train_model()
# future_dates = pd.to_datetime(['2023-12-05', '2023-12-06'])
# predictions = model.predict(future_dates)
# print(predictions)