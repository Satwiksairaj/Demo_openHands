import tkinter as tk
from calculator import Calculator

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.calculator = Calculator()

        self.expression = ""
        self.text_input = tk.StringVar()

        # Entry widget for displaying the expression
        self.entry = tk.Entry(root, textvariable=self.text_input, font=('arial', 20, 'bold'), bd=30, insertwidth=4, width=14, justify='right')
        self.entry.grid(columnspan=4)

        # Button layout
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3),
            ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('/', 4, 3),
            ('sqrt', 5, 0), ('^', 5, 1), ('sin', 5, 2), ('cos', 5, 3),
            ('tan', 6, 0), ('log', 6, 1), ('exp', 6, 2), ('(', 6, 3),
            (')', 7, 0)
        ]

        for (text, row, col) in buttons:
            self.create_button(text, row, col)

    def create_button(self, text, row, col):
        button = tk.Button(self.root, text=text, padx=20, pady=20, font=('arial', 20, 'bold'),
                           command=lambda: self.on_button_click(text))
        button.grid(row=row, column=col)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.text_input.set("")
        elif char == '=':
            try:
                result = self.calculator.evaluate(self.expression)
                self.text_input.set(result)
                self.expression = str(result)
            except Exception as e:
                self.text_input.set("Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.text_input.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calculator_gui = CalculatorGUI(root)
    root.mainloop()