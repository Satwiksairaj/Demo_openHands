import math

class Calculator:
    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self._save_to_history('add', a, b, result)
        return result

    def subtract(self, a, b):
        result = a - b
        self._save_to_history('subtract', a, b, result)
        return result

    def multiply(self, a, b):
        result = a * b
        self._save_to_history('multiply', a, b, result)
        return result

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        result = a / b
        self._save_to_history('divide', a, b, result)
        return result

    def power(self, a, b):
        result = math.pow(a, b)
        self._save_to_history('power', a, b, result)
        return result

    def sqrt(self, a):
        if a < 0:
            raise ValueError("Cannot take the square root of a negative number.")
        result = math.sqrt(a)
        self._save_to_history('sqrt', a, None, result)
        return result

    def _save_to_history(self, operation, a, b, result):
        if b is not None:
            self.history.append(f"{operation}({a}, {b}) = {result}")
        else:
            self.history.append(f"{operation}({a}) = {result}")

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history = []

if __name__ == "__main__":
    calc = Calculator()
    print(calc.add(5, 3))
    print(calc.subtract(10, 4))
    print(calc.multiply(2, 3))
    print(calc.divide(8, 2))
    print(calc.power(2, 3))
    print(calc.sqrt(16))
    print("History:")
    for record in calc.get_history():
        print(record)
    calc.clear_history()
    print("History after clearing:")
    print(calc.get_history())