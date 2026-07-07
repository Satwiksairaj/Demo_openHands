import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def power(a, b):
    return math.pow(a, b)

def sqrt(a):
    if a < 0:
        raise ValueError("Cannot take the square root of a negative number.")
    return math.sqrt(a)

def format_operation(operation, a, b=None, result=None):
    if b is not None:
        return f"{operation}({a}, {b}) = {result}"
    else:
        return f"{operation}({a}) = {result}"