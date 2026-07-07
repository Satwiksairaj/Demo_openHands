class HistoryManager:
    def __init__(self):
        self.history = []

    def add_record(self, operation, operands, result):
        record = f"{operation}({', '.join(map(str, operands))}) = {result}"
        self.history.append(record)

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history.clear()