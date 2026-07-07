import tkinter as tk
from calculator_app import Calculator

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.calculator = Calculator(mode='basic')
        self.create_widgets()

    def create_widgets(self):
        self.display = tk.Entry(self.root, width=35, borderwidth=5)
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        button_texts = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('C', 5, 0), ('sqrt', 5, 1), ('^', 5, 2), ('mode', 5, 3)
        ]

        for (text, row, col) in button_texts:
            self.create_button(text, row, col)

    def create_button(self, text, row, col):
        button = tk.Button(self.root, text=text, padx=20, pady=20, command=lambda: self.on_button_click(text))
        button.grid(row=row, column=col)

    def on_button_click(self, char):
        if char == 'C':
            self.display.delete(0, tk.END)
        elif char == '=':
            try:
                expression = self.display.get()
                result = self.evaluate_expression(expression)
                self.display.delete(0, tk.END)
                self.display.insert(0, str(result))
            except Exception as e:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
        elif char == 'mode':
            self.toggle_mode()
        else:
            current_text = self.display.get()
            self.display.delete(0, tk.END)
            self.display.insert(0, current_text + char)

    def evaluate_expression(self, expression):
        # Simple parser for the expression
        if '^' in expression:
            base, exp = expression.split('^')
            return self.calculator.calculate('power', float(base), float(exp))
        elif 'sqrt' in expression:
            _, num = expression.split('sqrt')
            return self.calculator.calculate('sqrt', float(num))
        else:
            return eval(expression)

    def toggle_mode(self):
        if self.calculator.mode == 'basic':
            self.calculator.mode = 'scientific'
        else:
            self.calculator.mode = 'basic'
        self.display.delete(0, tk.END)
        self.display.insert(0, f"Mode: {self.calculator.mode}")

def main():
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()