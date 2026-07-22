import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_addition(self):
        self.assertEqual(self.calculator.evaluate("2 + 3"), 5)
        self.assertEqual(self.calculator.evaluate("0 + 0"), 0)
        self.assertEqual(self.calculator.evaluate("-1 + 1"), 0)

    def test_subtraction(self):
        self.assertEqual(self.calculator.evaluate("5 - 3"), 2)
        self.assertEqual(self.calculator.evaluate("0 - 0"), 0)
        self.assertEqual(self.calculator.evaluate("-1 - 1"), -2)

    def test_multiplication(self):
        self.assertEqual(self.calculator.evaluate("4 * 3"), 12)
        self.assertEqual(self.calculator.evaluate("0 * 5"), 0)
        self.assertEqual(self.calculator.evaluate("-2 * 3"), -6)

    def test_division(self):
        self.assertEqual(self.calculator.evaluate("10 / 2"), 5)
        self.assertEqual(self.calculator.evaluate("9 / 3"), 3)
        self.assertEqual(self.calculator.evaluate("-6 / 2"), -3)
        self.assertEqual(self.calculator.evaluate("1 / 0"), "Error: float division by zero")

    def test_exponentiation(self):
        self.assertEqual(self.calculator.evaluate("2 ^ 3"), 8)
        self.assertEqual(self.calculator.evaluate("5 ^ 0"), 1)
        self.assertEqual(self.calculator.evaluate("-2 ^ 2"), 4)

    def test_sqrt(self):
        self.assertEqual(self.calculator.evaluate("sqrt(4)"), 2)
        self.assertEqual(self.calculator.evaluate("sqrt(0)"), 0)
        self.assertEqual(self.calculator.evaluate("sqrt(9)"), 3)

    def test_trigonometric_functions(self):
        self.assertAlmostEqual(self.calculator.evaluate("sin(0)"), 0)
        self.assertAlmostEqual(self.calculator.evaluate("cos(0)"), 1)
        self.assertAlmostEqual(self.calculator.evaluate("tan(0)"), 0)

    def test_logarithm(self):
        self.assertEqual(self.calculator.evaluate("log(1)"), 0)
        self.assertEqual(self.calculator.evaluate("log(exp(1))"), 1)

    def test_invalid_expression(self):
        self.assertEqual(self.calculator.evaluate("2 +"), "Error: pop from empty list")
        self.assertEqual(self.calculator.evaluate("sqrt(-1)"), "Error: math domain error")
        self.assertEqual(self.calculator.evaluate("log(-1)"), "Error: math domain error")

if __name__ == '__main__':
    unittest.main()