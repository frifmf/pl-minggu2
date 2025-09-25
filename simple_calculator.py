import tkinter as tk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Calculator")
        self.geometry("300x400")
        self.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        input_frame = tk.Frame(self, width=312, height=50, bd=0)
        input_frame.pack(side=tk.TOP)

        input_field = tk.Entry(input_frame, font=('arial', 18, 'bold'),
                               textvariable=self.input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=10)

        btns_frame = tk.Frame(self, width=312, height=272.5, bg="grey")
        btns_frame.pack()

        # First row
        self.create_btn(btns_frame, "C", 0, 0, lambda: self.btn_clear(), "#f76c6c")
        self.create_btn(btns_frame, "/", 0, 1, lambda: self.btn_click("/"), "#ffb74d")
        self.create_btn(btns_frame, "*", 0, 2, lambda: self.btn_click("*"), "#ffb74d")
        self.create_btn(btns_frame, "-", 0, 3, lambda: self.btn_click("-"), "#ffb74d")

        # Second row
        self.create_btn(btns_frame, "7", 1, 0, lambda: self.btn_click("7"))
        self.create_btn(btns_frame, "8", 1, 1, lambda: self.btn_click("8"))
        self.create_btn(btns_frame, "9", 1, 2, lambda: self.btn_click("9"))
        self.create_btn(btns_frame, "+", 1, 3, lambda: self.btn_click("+"), "#ffb74d")

        # Third row
        self.create_btn(btns_frame, "4", 2, 0, lambda: self.btn_click("4"))
        self.create_btn(btns_frame, "5", 2, 1, lambda: self.btn_click("5"))
        self.create_btn(btns_frame, "6", 2, 2, lambda: self.btn_click("6"))
        self.create_btn(btns_frame, "=", 2, 3, lambda: self.btn_equal(), "#64b5f6", "#fff")

        # Fourth row
        self.create_btn(btns_frame, "1", 3, 0, lambda: self.btn_click("1"))
        self.create_btn(btns_frame, "2", 3, 1, lambda: self.btn_click("2"))
        self.create_btn(btns_frame, "3", 3, 2, lambda: self.btn_click("3"))
        self.create_btn(btns_frame, ".", 3, 3, lambda: self.btn_click("."))

        # Fifth row
        self.create_btn(btns_frame, "0", 4, 0, lambda: self.btn_click("0"), width=21, colspan=3)
        
    def create_btn(self, frame, text, row, col, cmd, bg="#e0e0e0", fg="#000", width=10, colspan=1):
        btn = tk.Button(frame, text=text, fg=fg, width=width, height=3, bd=0, bg=bg,
                        cursor="hand2", command=cmd)
        btn.grid(row=row, column=col, columnspan=colspan, padx=1, pady=1)

    def btn_click(self, item):
        self.expression += str(item)
        self.input_text.set(self.expression)

    def btn_clear(self):
        self.expression = ""
        self.input_text.set("")

    def btn_equal(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except Exception:
            self.input_text.set("Error")
            self.expression = ""

if __name__ == "__main__":
    calc = Calculator()
    calc.mainloop()