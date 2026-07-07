import math

def sin(degrees):
    """Calculate the sine of an angle in degrees."""
    return math.sin(math.radians(degrees))

def cos(degrees):
    """Calculate the cosine of an angle in degrees."""
    return math.cos(math.radians(degrees))

def tan(degrees):
    """Calculate the tangent of an angle in degrees."""
    return math.tan(math.radians(degrees))

def log(value, base=math.e):
    """Calculate the logarithm of a value with a specified base."""
    if value <= 0:
        raise ValueError("Logarithm undefined for non-positive values.")
    return math.log(value, base)

def exp(value):
    """Calculate the exponential of a value."""
    return math.exp(value)

def factorial(value):
    """Calculate the factorial of a non-negative integer."""
    if value < 0:
        raise ValueError("Factorial undefined for negative values.")
    return math.factorial(value)

def power(base, exponent):
    """Calculate the power of a base raised to an exponent."""
    return math.pow(base, exponent)

def sqrt(value):
    """Calculate the square root of a non-negative value."""
    if value < 0:
        raise ValueError("Square root undefined for negative values.")
    return math.sqrt(value)