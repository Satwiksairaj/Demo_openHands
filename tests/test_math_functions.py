import unittest
import math
from math_functions import sin, cos, tan, log, exp, factorial, power, sqrt

class TestMathFunctions(unittest.TestCase):

    def test_sin(self):
        self.assertAlmostEqual(sin(0), 0.0, places=5)
        self.assertAlmostEqual(sin(30), 0.5, places=5)
        self.assertAlmostEqual(sin(90), 1.0, places=5)

    def test_cos(self):
        self.assertAlmostEqual(cos(0), 1.0, places=5)
        self.assertAlmostEqual(cos(60), 0.5, places=5)
        self.assertAlmostEqual(cos(90), 0.0, places=5)

    def test_tan(self):
        self.assertAlmostEqual(tan(0), 0.0, places=5)
        self.assertAlmostEqual(tan(45), 1.0, places=5)
        self.assertAlmostEqual(tan(90), math.tan(math.radians(90)), places=5)

    def test_log(self):
        self.assertAlmostEqual(log(math.e), 1.0, places=5)
        self.assertAlmostEqual(log(10, 10), 1.0, places=5)
        with self.assertRaises(ValueError):
            log(-1)

    def test_exp(self):
        self.assertAlmostEqual(exp(0), 1.0, places=5)
        self.assertAlmostEqual(exp(1), math.e, places=5)

    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)
        self.assertEqual(power(5, 0), 1)

    def test_sqrt(self):
        self.assertEqual(sqrt(4), 2)
        self.assertEqual(sqrt(0), 0)
        with self.assertRaises(ValueError):
            sqrt(-1)

if __name__ == '__main__':
    unittest.main()