import tkinter as tk
import math

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x650")

display = tk.Entry(root, font=("Arial", 20), justify="right",
                   borderwidth=2, relief="solid")
display.grid(row=0, column=0, columnspan=4,
             padx=10, pady=20, ipady=10, sticky="nsew")

expression = ""
scientific = False
num_buttons = []
sci_buttons = []

def update_display(value):
    display.delete(0, tk.END)
    display.insert(0, value)

def click(char):
    global expression
    expression += str(char)
    update_display(expression)

def equals():
    global expression
    try:
        result = eval(expression)
        expression = str(result)
        update_display(expression)
    except:
        update_display("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    update_display("")

def backspace():
    global expression
    expression = expression[:-1]
    update_display(expression)

def sin_func(): calculate(lambda x: math.sin(math.radians(x)))
def cos_func(): calculate(lambda x: math.cos(math.radians(x)))
def tan_func(): calculate(lambda x: math.tan(math.radians(x)))
def sqrt_func(): calculate(math.sqrt)
def square_func(): calculate(lambda x: x ** 2)
def inverse_func(): calculate(lambda x: 1 / x)
def log_func(): calculate(math.log10)
def ln_func(): calculate(math.log)
def fact_func(): calculate(lambda x: math.factorial(int(x)))

def calculate(func):
    global expression
    try:
        value = float(display.get())
        result = func(value)
        expression = str(result)
        update_display(expression)
    except:
        update_display("Error")
        expression = ""

def toggle_mode():
    global scientific
    scientific = not scientific

    for btn in num_buttons:
        btn.grid_remove()

    for btn in sci_buttons:
        btn.grid_remove()

    if scientific:
        for btn in sci_buttons:
            btn.grid()
        toggle_btn.config(text="123")
    else:
        for btn in num_buttons:
            btn.grid()
        toggle_btn.config(text="SCI")


buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2),
    ('4',2,0), ('5',2,1), ('6',2,2),
    ('1',3,0), ('2',3,1), ('3',3,2),
    ('0',4,0), ('.',4,1), ('00',4,2),
]

for txt,r,c in buttons:
    b = tk.Button(root, text=txt, font=("Arial",18),
                  command=lambda x=txt: click(x))
    b.grid(row=r+1, column=c, sticky="nsew", padx=5, pady=5, ipady=15)
    num_buttons.append(b)

# Scientific Buttons (same positions)
sci_map = [
    ("SIN", sin_func), ("COS", cos_func), ("TAN", tan_func),
    ("√", sqrt_func), ("x²", square_func), ("xʸ", lambda: click("**")),
    ("!", fact_func), ("log", log_func), ("ln", ln_func),
    ("(", lambda: click("(")), (")", lambda: click(")")), ("1/x", inverse_func)
]

idx = 0
for r in range(1,5):
    for c in range(3):
        if idx < len(sci_map):
            text, func = sci_map[idx]
            b = tk.Button(root, text=text, font=("Arial",16),
                          command=func, bg="lightblue")
            b.grid(row=r+1, column=c, sticky="nsew",
                   padx=5, pady=5, ipady=15)
            sci_buttons.append(b)
            idx += 1

# Operators (FIXED POSITIONS)
ops = [
    ('/',1,3), ('*',2,3),
    ('-',3,3), ('+',4,3)
]

for txt,r,c in ops:
    tk.Button(root, text=txt, font=("Arial",18),
              command=lambda x=txt: click(x)).grid(
        row=r+1, column=c, sticky="nsew", padx=5, pady=5, ipady=15)

tk.Button(root, text="=", font=("Arial",18),
          command=equals, bg="green", fg="white").grid(
    row=7, column=3, sticky="nsew", padx=5, pady=5, ipady=15)

tk.Button(root, text="C", font=("Arial",18),
          command=clear, bg="red", fg="white").grid(
    row=7, column=0, columnspan=2, sticky="nsew", padx=5, pady=5, ipady=15)

tk.Button(root, text="←", font=("Arial",18),
          command=backspace, bg="orange", fg="white").grid(
    row=7, column=2, sticky="nsew", padx=5, pady=5, ipady=15)

toggle_btn = tk.Button(root, text="SCI", font=("Arial",14),
                       command=toggle_mode, bg="purple", fg="white")
toggle_btn.grid(row=6, column=0, columnspan=4,
                sticky="nsew", padx=5, pady=5)

# Grid setup
for i in range(7):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

toggle_mode()  # start in normal mode
root.mainloop()
