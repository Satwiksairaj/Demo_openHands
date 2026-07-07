import math

class Calculator:
    def __init__(self, mode='basic'):
        self.mode = mode

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

    def power(self, a, b):
        return a ** b

    def sqrt(self, a):
        if a < 0:
            raise ValueError("Cannot take the square root of a negative number.")
        return math.sqrt(a)

    def sin(self, a):
        return math.sin(math.radians(a))

    def cos(self, a):
        return math.cos(math.radians(a))

    def tan(self, a):
        return math.tan(math.radians(a))

    def factorial(self, a):
        if a < 0:
            raise ValueError("Cannot take factorial of a negative number.")
        return math.factorial(a)

    def calculate(self, operation, *args):
        if self.mode == 'basic':
            if operation in ['add', 'subtract', 'multiply', 'divide']:
                return getattr(self, operation)(*args)
            else:
                raise ValueError(f"Operation '{operation}' not supported in basic mode.")
        elif self.mode == 'scientific':
            if operation in ['add', 'subtract', 'multiply', 'divide', 'power', 'sqrt', 'sin', 'cos', 'tan', 'factorial']:
                return getattr(self, operation)(*args)
            else:
                raise ValueError(f"Operation '{operation}' not supported in scientific mode.")
        else:
            raise ValueError(f"Unknown mode '{self.mode}'.")

def main():
    calc = Calculator(mode='scientific')
    print("Scientific Calculator Mode:")
    print("Add 5 + 3:", calc.calculate('add', 5, 3))
    print("Subtract 10 - 4:", calc.calculate('subtract', 10, 4))
    print("Multiply 6 * 7:", calc.calculate('multiply', 6, 7))
    print("Divide 8 / 2:", calc.calculate('divide', 8, 2))
    print("Power 2 ^ 3:", calc.calculate('power', 2, 3))
    print("Square root of 16:", calc.calculate('sqrt', 16))
    print("Sine of 30 degrees:", calc.calculate('sin', 30))
    print("Cosine of 60 degrees:", calc.calculate('cos', 60))
    print("Tangent of 45 degrees:", calc.calculate('tan', 45))
    print("Factorial of 5:", calc.calculate('factorial', 5))

    calc_basic = Calculator(mode='basic')
    print("\nBasic Calculator Mode:")
    print("Add 5 + 3:", calc_basic.calculate('add', 5, 3))
    print("Subtract 10 - 4:", calc_basic.calculate('subtract', 10, 4))
    print("Multiply 6 * 7:", calc_basic.calculate('multiply', 6, 7))
    print("Divide 8 / 2:", calc_basic.calculate('divide', 8, 2))
    try:
        print("Power 2 ^ 3:", calc_basic.calculate('power', 2, 3))
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()