import unittest
import tkinter as tk
from ui import CalculatorUI

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.root = tk.Tk()
        self.app = CalculatorUI(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initial_display(self):
        self.assertEqual(self.app.display.get(), "")

    def test_button_clicks(self):
        self.app.on_button_click('1')
        self.app.on_button_click('2')
        self.app.on_button_click('3')
        self.assertEqual(self.app.display.get(), "123")

    def test_clear_button(self):
        self.app.on_button_click('1')
        self.app.on_button_click('C')
        self.assertEqual(self.app.display.get(), "")

    def test_addition(self):
        self.app.on_button_click('1')
        self.app.on_button_click('+')
        self.app.on_button_click('2')
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "3")

    def test_subtraction(self):
        self.app.on_button_click('5')
        self.app.on_button_click('-')
        self.app.on_button_click('2')
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "3")

    def test_multiplication(self):
        self.app.on_button_click('3')
        self.app.on_button_click('*')
        self.app.on_button_click('4')
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "12")

    def test_division(self):
        self.app.on_button_click('8')
        self.app.on_button_click('/')
        self.app.on_button_click('2')
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "4")

    def test_division_by_zero(self):
        self.app.on_button_click('8')
        self.app.on_button_click('/')
        self.app.on_button_click('0')
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "Error")

    def test_square_root(self):
        self.app.on_button_click('9')
        self.app.on_button_click('sqrt')
        self.assertEqual(self.app.display.get(), "3.0")

    def test_power(self):
        self.app.on_button_click('2')
        self.app.on_button_click('^')
        self.app.on_button_click('3')
        self.app.on_button_click('=')
        self.assertEqual(self.app.display.get(), "8")

    def test_history_window(self):
        self.app.on_button_click('1')
        self.app.on_button_click('+')
        self.app.on_button_click('1')
        self.app.on_button_click('=')
        self.app.on_button_click('history')
        history_window = self.root.winfo_children()[-1]
        self.assertIsInstance(history_window, tk.Toplevel)
        history_text = history_window.winfo_children()[0]
        self.assertIn("add(1, 1) = 2", history_text.get("1.0", tk.END))

if __name__ == '__main__':
    unittest.main()