import unittest
from history import HistoryManager

class TestHistoryManager(unittest.TestCase):

    def setUp(self):
        self.history_manager = HistoryManager()

    def test_add_record(self):
        self.history_manager.add_record("add", [1, 2], 3)
        self.history_manager.add_record("subtract", [5, 3], 2)
        history = self.history_manager.get_history()
        self.assertEqual(len(history), 2)
        self.assertIn("add(1, 2) = 3", history)
        self.assertIn("subtract(5, 3) = 2", history)

    def test_get_history(self):
        self.history_manager.add_record("multiply", [3, 4], 12)
        self.history_manager.add_record("divide", [10, 2], 5)
        history = self.history_manager.get_history()
        self.assertEqual(history, ["multiply(3, 4) = 12", "divide(10, 2) = 5"])

    def test_clear_history(self):
        self.history_manager.add_record("power", [2, 3], 8)
        self.history_manager.clear_history()
        history = self.history_manager.get_history()
        self.assertEqual(len(history), 0)

if __name__ == '__main__':
    unittest.main()