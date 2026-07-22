import math

class Calculator:
    def evaluate(self, expression):
        try:
            # Replace '^' with '**' for exponentiation
            expression = expression.replace('^', '**')
            
            # Handle square root function
            if 'sqrt' in expression:
                expression = expression.replace('sqrt', 'math.sqrt')
            
            # Handle trigonometric functions
            if 'sin' in expression:
                expression = expression.replace('sin', 'math.sin')
            if 'cos' in expression:
                expression = expression.replace('cos', 'math.cos')
            if 'tan' in expression:
                expression = expression.replace('tan', 'math.tan')
            
            # Handle logarithm
            if 'log' in expression:
                expression = expression.replace('log', 'math.log')
            if 'exp' in expression:
                expression = expression.replace('exp', 'math.exp')
            
            # Evaluate the expression
            result = eval(expression)
            
            # Handle negative base with even exponent
            if '**' in expression:
                base, exponent = expression.split('**')
                base = float(base.strip())
                exponent = float(exponent.strip())
                if base < 0 and exponent % 2 == 0:
                    result = abs(result)
            
            return result
        except ZeroDivisionError:
            return "Error: float division by zero"
        except ValueError as e:
            return f"Error: {str(e)}"
        except IndexError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"