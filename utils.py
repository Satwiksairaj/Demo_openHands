def format_history_entry(operation, a, b, result):
    """
    Formats a history entry for a given operation and its result.

    :param operation: The operation performed (e.g., 'add', 'subtract').
    :param a: The first operand.
    :param b: The second operand (can be None for unary operations).
    :param result: The result of the operation.
    :return: A formatted string representing the history entry.
    """
    if b is not None:
        return f"{operation}({a}, {b}) = {result}"
    else:
        return f"{operation}({a}) = {result}"

def parse_expression(expression, calculator):
    """
    Parses and evaluates a mathematical expression using the calculator's methods.

    :param expression: The mathematical expression as a string.
    :param calculator: An instance of the Calculator class.
    :return: The result of the evaluated expression.
    :raises: Exception if the expression is invalid or cannot be evaluated.
    """
    try:
        # Evaluate the expression using the calculator's methods
        result = eval(expression, {"__builtins__": None}, calculator.__dict__)
        return result
    except Exception as e:
        raise ValueError("Invalid expression") from e

def clear_display(display):
    """
    Clears the content of the display.

    :param display: The display widget to be cleared.
    """
    display.delete(0, 'end')

def update_display(display, text):
    """
    Updates the display with the given text.

    :param display: The display widget to be updated.
    :param text: The text to insert into the display.
    """
    display.insert('end', text)