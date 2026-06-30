class CalculationHistory:
    def __init__(self):
        self.history = []

    def add_record(self, expression, result):
        self.history.append(f"{expression} = {result}")

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history.clear()

if __name__ == "__main__":
    history = CalculationHistory()
    # Example usage
    history.add_record("5 + 3", 8)
    history.add_record("10 / 2", 5)
    print("History:")
    for record in history.get_history():
        print(record)
    history.clear_history()
    print("History after clearing:")
    print(history.get_history())