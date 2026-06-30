import matplotlib.pyplot as plt

class VisualizationTools:
    @staticmethod
    def plot_line_chart(dates, predictions):
        """
        Plot a line chart for the given dates and predictions.

        :param dates: List of dates as strings.
        :param predictions: List of predicted values.
        """
        plt.figure(figsize=(10, 5))
        plt.plot(dates, predictions, marker='o', linestyle='-', color='b')
        plt.title('Predicted Stock Prices Over Time')
        plt.xlabel('Date')
        plt.ylabel('Predicted Price')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.grid(True)
        plt.show()

    @staticmethod
    def plot_bar_graph(dates, predictions):
        """
        Plot a bar graph for the given dates and predictions.

        :param dates: List of dates as strings.
        :param predictions: List of predicted values.
        """
        plt.figure(figsize=(10, 5))
        plt.bar(dates, predictions, color='g')
        plt.title('Predicted Stock Prices Over Time')
        plt.xlabel('Date')
        plt.ylabel('Predicted Price')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.grid(axis='y')
        plt.show()