import unittest
from history import History

class TestHistory(unittest.TestCase):

    def setUp(self):
        self.history = History()

    def test_add_entry(self):
        self.history.add_entry("add(1, 2)", 3)
        self.assertIn("add(1, 2) = 3", self.history.get_entries())

    def test_get_entries(self):
        self.history.add_entry("add(1, 2)", 3)
        self.history.add_entry("subtract(5, 3)", 2)
        entries = self.history.get_entries()
        self.assertEqual(len(entries), 2)
        self.assertEqual(entries[0], "add(1, 2) = 3")
        self.assertEqual(entries[1], "subtract(5, 3) = 2")

    def test_clear_entries(self):
        self.history.add_entry("add(1, 2)", 3)
        self.history.clear_entries()
        self.assertEqual(len(self.history.get_entries()), 0)

if __name__ == '__main__':
    unittest.main()