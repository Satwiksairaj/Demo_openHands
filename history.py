class CalculationHistory:
    def __init__(self, max_size=10):
        self.max_size = max_size
        self.history = []

    def add_record(self, expression, result):
        """Add a new calculation record to the history."""
        if len(self.history) >= self.max_size:
            self.history.pop(0)
        self.history.append((expression, result))

    def get_history(self):
        """Return the list of calculation records."""
        return self.history

    def clear_history(self):
        """Clear all records from the history."""
        self.history.clear()

    def __str__(self):
        """Return a string representation of the calculation history."""
        return "\n".join([f"{expr} = {res}" for expr, res in self.history])

# Example usage
if __name__ == "__main__":
    history = CalculationHistory()
    history.add_record("5 + 3", 8)
    history.add_record("10 - 2", 8)
    history.add_record("6 * 7", 42)
    print("Calculation History:")
    print(history)
    history.clear_history()
    print("History after clearing:")
    print(history)