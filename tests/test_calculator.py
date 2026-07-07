import unittest
from calculator_app import Calculator

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.basic_calc = Calculator(mode='basic')
        self.sci_calc = Calculator(mode='scientific')

    def test_addition_basic(self):
        result = self.basic_calc.calculate('add', 5, 3)
        self.assertEqual(result, 8)

    def test_subtraction_basic(self):
        result = self.basic_calc.calculate('subtract', 10, 4)
        self.assertEqual(result, 6)

    def test_multiplication_basic(self):
        result = self.basic_calc.calculate('multiply', 6, 7)
        self.assertEqual(result, 42)

    def test_division_basic(self):
        result = self.basic_calc.calculate('divide', 8, 2)
        self.assertEqual(result, 4)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            self.basic_calc.calculate('divide', 8, 0)

    def test_power_scientific(self):
        result = self.sci_calc.calculate('power', 2, 3)
        self.assertEqual(result, 8)

    def test_sqrt_scientific(self):
        result = self.sci_calc.calculate('sqrt', 16)
        self.assertEqual(result, 4)

    def test_sin_scientific(self):
        result = self.sci_calc.calculate('sin', 30)
        self.assertAlmostEqual(result, 0.5, places=5)

    def test_cos_scientific(self):
        result = self.sci_calc.calculate('cos', 60)
        self.assertAlmostEqual(result, 0.5, places=5)

    def test_tan_scientific(self):
        result = self.sci_calc.calculate('tan', 45)
        self.assertAlmostEqual(result, 1.0, places=5)

    def test_factorial_scientific(self):
        result = self.sci_calc.calculate('factorial', 5)
        self.assertEqual(result, 120)

    def test_mode_switching(self):
        self.assertEqual(self.basic_calc.mode, 'basic')
        self.basic_calc.mode = 'scientific'
        self.assertEqual(self.basic_calc.mode, 'scientific')

    def test_unsupported_operation_basic(self):
        with self.assertRaises(ValueError):
            self.basic_calc.calculate('power', 2, 3)

    def test_unsupported_operation_scientific(self):
        with self.assertRaises(ValueError):
            self.sci_calc.calculate('unsupported', 2, 3)

if __name__ == '__main__':
    unittest.main()