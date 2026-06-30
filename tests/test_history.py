import unittest
from history import CalculationHistory

class TestCalculationHistory(unittest.TestCase):
    def setUp(self):
        self.history = CalculationHistory()

    def test_add_record(self):
        self.history.add_record("5 + 3", 8)
        self.history.add_record("10 / 2", 5)
        self.assertEqual(len(self.history.get_history()), 2)
        self.assertIn("5 + 3 = 8", self.history.get_history())
        self.assertIn("10 / 2 = 5", self.history.get_history())

    def test_get_history(self):
        self.history.add_record("2 * 3", 6)
        self.history.add_record("sqrt(16)", 4)
        history = self.history.get_history()
        self.assertEqual(history, ["2 * 3 = 6", "sqrt(16) = 4"])

    def test_clear_history(self):
        self.history.add_record("5 - 2", 3)
        self.history.clear_history()
        self.assertEqual(len(self.history.get_history()), 0)

if __name__ == '__main__':
    unittest.main()