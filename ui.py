import tkinter as tk
from calculator import Calculator

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.calculator = Calculator()
        self.create_widgets()

    def create_widgets(self):
        self.display = tk.Entry(self.root, font=("Arial", 24), borderwidth=2, relief="solid")
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew")

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', 'C', '=', '+',
            'sqrt', '^', 'history'
        ]

        for i, button in enumerate(buttons):
            tk.Button(self.root, text=button, font=("Arial", 18), command=lambda b=button: self.on_button_click(b)).grid(
                row=(i // 4) + 1, column=i % 4, sticky="nsew"
            )

        for i in range(5):
            self.root.grid_rowconfigure(i, weight=1)
            self.root.grid_columnconfigure(i, weight=1)

    def on_button_click(self, button):
        if button.isdigit() or button == '.':
            self.display.insert(tk.END, button)
        elif button in ['+', '-', '*', '/', '^']:
            self.display.insert(tk.END, f" {button} ")
        elif button == 'C':
            self.display.delete(0, tk.END)
        elif button == '=':
            self.calculate_result()
        elif button == 'sqrt':
            self.calculate_sqrt()
        elif button == 'history':
            self.show_history()

    def calculate_result(self):
        try:
            expression = self.display.get()
            result = eval(expression, {"__builtins__": None}, self.calculator.__dict__)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, str(result))
        except Exception as e:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Error")

    def calculate_sqrt(self):
        try:
            value = float(self.display.get())
            result = self.calculator.sqrt(value)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, str(result))
        except Exception as e:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Error")

    def show_history(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("History")
        history_text = tk.Text(history_window, wrap="word", font=("Arial", 12))
        history_text.pack(expand=True, fill="both")
        history_text.insert(tk.END, "\n".join(self.calculator.get_history()))
        history_text.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()