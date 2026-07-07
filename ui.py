import tkinter as tk
from calculator import Calculator

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.calculator = Calculator()

        self.display = tk.Entry(root, font=("Arial", 16), borderwidth=2, relief="solid")
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew")

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('sqrt', 5, 0), ('^', 5, 1), ('History', 5, 2, 2)
        ]

        for (text, row, col, colspan) in buttons:
            self.create_button(text, row, col, colspan)

        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)
            self.root.grid_columnconfigure(i, weight=1)

    def create_button(self, text, row, col, colspan=1):
        button = tk.Button(self.root, text=text, font=("Arial", 14), command=lambda: self.on_button_click(text))
        button.grid(row=row, column=col, columnspan=colspan, sticky="nsew")

    def on_button_click(self, char):
        if char == 'C':
            self.display.delete(0, tk.END)
        elif char == '=':
            try:
                expression = self.display.get()
                if '^' in expression:
                    base, exp = expression.split('^')
                    result = self.calculator.power(float(base), float(exp))
                else:
                    result = eval(expression)
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(result))
            except Exception as e:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
        elif char == 'sqrt':
            try:
                number = float(self.display.get())
                result = self.calculator.sqrt(number)
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(result))
            except ValueError:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
        elif char == 'History':
            history = "\n".join(self.calculator.get_history())
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, history)
        else:
            self.display.insert(tk.END, char)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()