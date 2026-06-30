import unittest
import matplotlib.pyplot as plt
from visualization import VisualizationTools

class TestVisualizationTools(unittest.TestCase):

    def setUp(self):
        # Sample data for testing
        self.dates = ['2023-12-01', '2023-12-02', '2023-12-03']
        self.predictions = [250, 260, 270]

    def test_plot_line_chart(self):
        # Test line chart plotting
        plt.figure()
        VisualizationTools.plot_line_chart(self.dates, self.predictions)
        # Check if the plot has been created with the correct number of lines
        self.assertEqual(len(plt.gca().lines), 1, "Line chart should have one line")
        plt.close()

    def test_plot_bar_graph(self):
        # Test bar graph plotting
        plt.figure()
        VisualizationTools.plot_bar_graph(self.dates, self.predictions)
        # Check if the plot has been created with the correct number of bars
        self.assertEqual(len(plt.gca().patches), len(self.dates), "Bar graph should have bars equal to the number of dates")
        plt.close()

if __name__ == "__main__":
    unittest.main()