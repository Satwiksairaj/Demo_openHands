class History:
    def __init__(self):
        self.entries = []

    def add_entry(self, operation, result):
        entry = f"{operation} = {result}"
        self.entries.append(entry)

    def get_entries(self):
        return self.entries

    def clear_entries(self):
        self.entries.clear()