import unittest
import tkinter as tk
from ui import CalculatorUI

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.root = tk.Tk()
        self.app = CalculatorUI(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_button_click_addition(self):
        self.app.display.insert(0, "2+3")
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "5")

    def test_button_click_subtraction(self):
        self.app.display.insert(0, "10-4")
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "6")

    def test_button_click_multiplication(self):
        self.app.display.insert(0, "3*7")
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "21")

    def test_button_click_division(self):
        self.app.display.insert(0, "8/2")
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "4.0")

    def test_button_click_sqrt(self):
        self.app.display.insert(0, "16")
        self.app.on_button_click('sqrt')
        self.assertEqual(self.app.display.get(), "4.0")

    def test_button_click_power(self):
        self.app.display.insert(0, "2^3")
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "8")

    def test_button_click_clear(self):
        self.app.display.insert(0, "12345")
        self.app.on_button_click('C')
        self.assertEqual(self.app.display.get(), "")

    def test_button_click_history(self):
        self.app.calculator.add(1, 2)
        self.app.calculator.subtract(5, 3)
        self.app.on_button_click('History')
        history = self.app.display.get()
        self.assertIn("add(1, 2) = 3", history)
        self.assertIn("subtract(5, 3) = 2", history)

if __name__ == '__main__':
    unittest.main()