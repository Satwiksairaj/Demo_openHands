import unittest
from memory import Memory

class TestMemory(unittest.TestCase):

    def setUp(self):
        self.memory = Memory()

    def test_initial_memory(self):
        self.assertEqual(self.memory.memory_recall(), 0.0)

    def test_memory_add(self):
        self.memory.memory_add(10)
        self.assertEqual(self.memory.memory_recall(), 10.0)

    def test_memory_subtract(self):
        self.memory.memory_add(10)
        self.memory.memory_subtract(3)
        self.assertEqual(self.memory.memory_recall(), 7.0)

    def test_memory_clear(self):
        self.memory.memory_add(10)
        self.memory.memory_clear()
        self.assertEqual(self.memory.memory_recall(), 0.0)

    def test_memory_operations(self):
        self.memory.memory_add(5)
        self.memory.memory_add(5)
        self.memory.memory_subtract(3)
        self.assertEqual(self.memory.memory_recall(), 7.0)
        self.memory.memory_clear()
        self.assertEqual(self.memory.memory_recall(), 0.0)

if __name__ == '__main__':
    unittest.main()