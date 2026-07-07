class Memory:
    def __init__(self):
        self.memory_value = 0.0

    def memory_add(self, value):
        """Add a value to the memory."""
        self.memory_value += value

    def memory_subtract(self, value):
        """Subtract a value from the memory."""
        self.memory_value -= value

    def memory_recall(self):
        """Recall the current value stored in memory."""
        return self.memory_value

    def memory_clear(self):
        """Clear the memory."""
        self.memory_value = 0.0

# Example usage
if __name__ == "__main__":
    memory = Memory()
    print("Initial memory:", memory.memory_recall())
    memory.memory_add(10)
    print("After adding 10:", memory.memory_recall())
    memory.memory_subtract(3)
    print("After subtracting 3:", memory.memory_recall())
    memory.memory_clear()
    print("After clearing memory:", memory.memory_recall())