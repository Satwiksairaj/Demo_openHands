import unittest
import tkinter as tk
from ui import CalculatorUI

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.app = CalculatorUI(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_button_click(self):
        # Simulate button clicks for "2", "+", "3", "="
        self.app.on_button_click('2')
        self.app.on_button_click('+')
        self.app.on_button_click('3')
        self.app.on_button_click('=')
        
        # Check if the result is correct
        result = self.app.entry.get()
        self.assertEqual(result, '5')

    def test_clear_functionality(self):
        # Simulate button clicks for "2", "+", "3", "C"
        self.app.on_button_click('2')
        self.app.on_button_click('+')
        self.app.on_button_click('3')
        self.app.on_button_click('C')
        
        # Check if the entry is cleared
        result = self.app.entry.get()
        self.assertEqual(result, '')

    def test_sqrt_functionality(self):
        # Simulate button clicks for "sqrt", "9", "="
        self.app.on_button_click('sqrt')
        self.app.on_button_click('9')
        self.app.on_button_click('=')
        
        # Check if the result is correct
        result = self.app.entry.get()
        self.assertEqual(result, '3.0')

    def test_factorial_functionality(self):
        # Simulate button clicks for "5", "!"
        self.app.on_button_click('5')
        self.app.on_button_click('!')
        
        # Check if the result is correct
        result = self.app.entry.get()
        self.assertEqual(result, '120')

    def test_log_functionality(self):
        # Simulate button clicks for "log", "100", "="
        self.app.on_button_click('log')
        self.app.on_button_click('100')
        self.app.on_button_click('=')
        
        # Check if the result is correct
        result = self.app.entry.get()
        self.assertAlmostEqual(float(result), 2.0)

if __name__ == '__main__':
    unittest.main()