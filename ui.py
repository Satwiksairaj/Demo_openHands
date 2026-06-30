import tkinter as tk
from tkinter import ttk
from dashboard import StockDashboard
from visualization import VisualizationTools

class StockPredictionUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Prediction UI")
        self.dashboard = StockDashboard(self.root)
        self.create_visualization_widgets()

    def create_visualization_widgets(self):
        # Create and place visualization widgets
        self.visualize_button = ttk.Button(self.root, text="Visualize Data", command=self.visualize_data)
        self.visualize_button.grid(row=4, column=0, columnspan=2, pady=10)

    def visualize_data(self):
        # Visualize the filtered data
        filtered_data = self.dashboard.filters.apply_filters(
            start_date=self.dashboard.stock_symbol_entry.get(),
            end_date=self.dashboard.date_range_entry.get(),
            category=self.dashboard.stock_symbol_entry.get()
        )

        if not filtered_data.empty:
            dates = filtered_data['date'].dt.strftime('%Y-%m-%d').tolist()
            prices = filtered_data['predicted_price'].tolist()
            VisualizationTools.plot_line_chart(dates, prices)
        else:
            print("No data available for visualization.")

if __name__ == "__main__":
    root = tk.Tk()
    app = StockPredictionUI(root)
    root.mainloop()