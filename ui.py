import tkinter as tk
from tkinter import messagebox
from calculator_app import Calculator

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.calculator = Calculator()

        self.create_widgets()

    def create_widgets(self):
        self.entry = tk.Entry(self.root, width=20, font=('Arial', 18), borderwidth=2, relief="solid")
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('C', 5, 0), ('sqrt', 5, 1), ('^', 5, 2), ('log', 5, 3),
            ('!', 6, 0)
        ]

        for (text, row, col) in buttons:
            button = tk.Button(self.root, text=text, width=5, height=2, font=('Arial', 14),
                               command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_button_click(self, char):
        if char == '=':
            self.calculate_result()
        elif char == 'C':
            self.entry.delete(0, tk.END)
        else:
            self.entry.insert(tk.END, char)

    def calculate_result(self):
        try:
            expression = self.entry.get()
            if '^' in expression:
                base, exp = expression.split('^')
                result = self.calculator.power(float(base), float(exp))
            elif 'sqrt' in expression:
                number = expression.replace('sqrt', '')
                result = self.calculator.sqrt(float(number))
            elif 'log' in expression:
                number = expression.replace('log', '')
                result = self.calculator.log(float(number))
            elif '!' in expression:
                number = expression.replace('!', '')
                result = self.calculator.factorial(int(number))
            else:
                result = eval(expression)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()