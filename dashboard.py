import tkinter as tk
from tkinter import ttk
from filters import PredictionFilters
from models import SalesPredictionModel
from visualization import VisualizationTools
import pandas as pd

class StockDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Prediction Dashboard")
        self.create_widgets()

    def create_widgets(self):
        # Create input fields for stock symbol and date range
        self.stock_symbol_label = ttk.Label(self.root, text="Stock Symbol:")
        self.stock_symbol_label.grid(row=0, column=0, padx=5, pady=5)
        self.stock_symbol_entry = ttk.Entry(self.root)
        self.stock_symbol_entry.grid(row=0, column=1, padx=5, pady=5)

        self.date_range_label = ttk.Label(self.root, text="Date Range (YYYY-MM-DD to YYYY-MM-DD):")
        self.date_range_label.grid(row=1, column=0, padx=5, pady=5)
        self.date_range_entry = ttk.Entry(self.root)
        self.date_range_entry.grid(row=1, column=1, padx=5, pady=5)

        # Create a button to apply filters and display predictions
        self.apply_button = ttk.Button(self.root, text="Apply Filters", command=self.apply_filters)
        self.apply_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Create a text widget to display results
        self.results_text = tk.Text(self.root, height=15, width=50)
        self.results_text.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

    def apply_filters(self):
        # Get input values
        stock_symbol = self.stock_symbol_entry.get()
        date_range = self.date_range_entry.get()

        # Parse date range
        start_date, end_date = date_range.split(" to ")
        start_date = pd.to_datetime(start_date)
        end_date = pd.to_datetime(end_date)

        # Load sample data (in a real application, this would be replaced with actual data loading)
        sample_data = pd.DataFrame({
            'date': pd.date_range(start='2023-12-01', periods=100, freq='D'),
            'predicted_price': [150 + i for i in range(100)]
        })

        # Apply filters
        filters = PredictionFilters(sample_data)
        filtered_data = filters.apply_filters(start_date=start_date, end_date=end_date)

        # Train model and make predictions
        model = SalesPredictionModel(filtered_data)
        model.train_model()
        predictions = model.predict(filtered_data['date'])

        # Display predictions
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"Predictions for {stock_symbol} from {start_date.date()} to {end_date.date()}:\n\n")
        for date, prediction in zip(filtered_data['date'], predictions):
            self.results_text.insert(tk.END, f"- {date.date()}: {prediction}\n")

        # Visualize predictions
        VisualizationTools.plot_line_chart(filtered_data['date'].astype(str), predictions)

if __name__ == "__main__":
    root = tk.Tk()
    app = StockDashboard(root)
    root.mainloop()