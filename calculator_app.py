import math

class Calculator:
    def add(self, a, b):
        try:
            return a + b
        except TypeError:
            raise ValueError("Invalid input: add function requires two numbers.")

    def subtract(self, a, b):
        try:
            return a - b
        except TypeError:
            raise ValueError("Invalid input: subtract function requires two numbers.")

    def multiply(self, a, b):
        try:
            return a * b
        except TypeError:
            raise ValueError("Invalid input: multiply function requires two numbers.")

    def divide(self, a, b):
        try:
            if b == 0:
                raise ValueError("Cannot divide by zero.")
            return a / b
        except TypeError:
            raise ValueError("Invalid input: divide function requires two numbers.")

    def power(self, a, b):
        try:
            return math.pow(a, b)
        except TypeError:
            raise ValueError("Invalid input: power function requires two numbers.")

    def sqrt(self, a):
        try:
            if a < 0:
                raise ValueError("Cannot take the square root of a negative number.")
            return math.sqrt(a)
        except TypeError:
            raise ValueError("Invalid input: sqrt function requires a number.")

    def factorial(self, a):
        try:
            if not isinstance(a, int) or a < 0:
                raise ValueError("Factorial function requires a non-negative integer.")
            return math.factorial(a)
        except TypeError:
            raise ValueError("Invalid input: factorial function requires a non-negative integer.")

    def log(self, a, base=10):
        try:
            if a <= 0:
                raise ValueError("Logarithm function requires a positive number.")
            return math.log(a, base)
        except TypeError:
            raise ValueError("Invalid input: log function requires a number and an optional base.")

if __name__ == "__main__":
    calc = Calculator()
    # Example usage
    print("Add: ", calc.add(5, 3))
    print("Subtract: ", calc.subtract(5, 3))
    print("Multiply: ", calc.multiply(5, 3))
    print("Divide: ", calc.divide(5, 3))
    print("Power: ", calc.power(5, 3))
    print("Square Root: ", calc.sqrt(25))
    print("Factorial: ", calc.factorial(5))
    print("Logarithm: ", calc.log(100))