import unittest
from history import CalculationHistory

class TestCalculationHistory(unittest.TestCase):

    def setUp(self):
        self.history = CalculationHistory(max_size=5)

    def test_add_record(self):
        self.history.add_record("5 + 3", 8)
        self.assertEqual(len(self.history.get_history()), 1)
        self.assertEqual(self.history.get_history()[0], ("5 + 3", 8))

    def test_history_limit(self):
        for i in range(6):
            self.history.add_record(f"calc {i}", i)
        self.assertEqual(len(self.history.get_history()), 5)
        self.assertEqual(self.history.get_history()[0], ("calc 1", 1))

    def test_clear_history(self):
        self.history.add_record("5 + 3", 8)
        self.history.clear_history()
        self.assertEqual(len(self.history.get_history()), 0)

    def test_str_representation(self):
        self.history.add_record("5 + 3", 8)
        self.history.add_record("10 - 2", 8)
        expected_str = "5 + 3 = 8\n10 - 2 = 8"
        self.assertEqual(str(self.history), expected_str)

if __name__ == '__main__':
    unittest.main()