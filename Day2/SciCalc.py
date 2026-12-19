import tkinter as tk
import math

root = tk.Tk()
root.title("Scientific Calculator")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

expr = ""
use_deg = True
display = tk.StringVar(value="0")
history = tk.StringVar(value="")

def fmt(v):
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(round(v, 10)) if isinstance(v, float) else str(v)

def sin_(x): return math.sin(math.radians(x) if use_deg else x)
def cos_(x): return math.cos(math.radians(x) if use_deg else x)
def tan_(x): return math.tan(math.radians(x) if use_deg else x)

SAFE = {"sin": sin_, "cos": cos_, "tan": tan_, "log": math.log10, "ln": math.log,
        "sqrt": math.sqrt, "fact": math.factorial, "pi": math.pi, "e": math.e,
        "abs": abs}

def refresh():
    display.set(expr if expr else "0")

def press(t):
    global expr
    if expr == "Error":
        expr = ""
    expr += t
    refresh()

def clear():
    global expr
    expr = ""
    history.set("")
    refresh()

def back():
    global expr
    expr = "" if expr == "Error" else expr[:-1]
    refresh()

def toggle_deg():
    global use_deg
    use_deg = not use_deg
    mode_btn.config(text="DEG" if use_deg else "RAD")

def equals():
    global expr
    if not expr:
        return
    try:
        e = expr.replace("^", "**").replace("×", "*").replace("÷", "/").replace("π", "pi")
        e = e.replace("√(", "sqrt(")
        result = eval(e, {"__builtins__": {}}, SAFE)
        history.set(expr + " =")
        expr = fmt(result)
    except Exception:
        history.set(expr)
        expr = "Error"
    refresh()

def negate():
    global expr
    if expr and expr != "Error":
        expr = expr[1:] if expr.startswith("-") else "-" + expr
        refresh()

tk.Label(root, textvariable=history, anchor="e", bg="#1e1e2e", fg="#9399b2",
         font=("Arial", 12)).grid(row=0, column=0, columnspan=5, sticky="we", padx=10, pady=(10, 0))
tk.Label(root, textvariable=display, anchor="e", bg="#1e1e2e", fg="white",
         font=("Arial", 28, "bold")).grid(row=1, column=0, columnspan=5, sticky="we", padx=10, pady=(0, 10))

# (label, command, colour)
NUM, OP, FN, EQ, CLR = "#313244", "#45475a", "#585b70", "#89b4fa", "#f38ba8"
rows = [
    [("sin", lambda: press("sin("), FN), ("cos", lambda: press("cos("), FN), ("tan", lambda: press("tan("), FN), ("log", lambda: press("log("), FN), ("ln", lambda: press("ln("), FN)],
    [("√", lambda: press("sqrt("), FN), ("x²", lambda: press("**2"), FN), ("xʸ", lambda: press("**"), FN), ("n!", lambda: press("fact("), FN), ("π", lambda: press("pi"), FN)],
    [("(", lambda: press("("), OP), (")", lambda: press(")"), OP), ("e", lambda: press("e"), FN), ("C", clear, CLR), ("⌫", back, CLR)],
    [("7", lambda: press("7"), NUM), ("8", lambda: press("8"), NUM), ("9", lambda: press("9"), NUM), ("÷", lambda: press("/"), OP), ("%", lambda: press("%"), OP)],
    [("4", lambda: press("4"), NUM), ("5", lambda: press("5"), NUM), ("6", lambda: press("6"), NUM), ("×", lambda: press("*"), OP), ("1/x", lambda: press("1/("), OP)],
    [("1", lambda: press("1"), NUM), ("2", lambda: press("2"), NUM), ("3", lambda: press("3"), NUM), ("−", lambda: press("-"), OP), ("±", negate, OP)],
    [("0", lambda: press("0"), NUM), (".", lambda: press("."), NUM), ("DEG", toggle_deg, FN), ("+", lambda: press("+"), OP), ("=", equals, EQ)],
]
for r, row in enumerate(rows, start=2):
    for c, (txt, cmd, color) in enumerate(row):
        b = tk.Button(root, text=txt, command=cmd, width=6, height=2, bg=color,
                      fg="black" if color in (EQ, CLR) else "white",
                      font=("Arial", 13, "bold"), relief="flat", activebackground="#cdd6f4")
        b.grid(row=r, column=c, padx=3, pady=3)
        if txt == "DEG":
            mode_btn = b

root.bind("<Return>", lambda e: equals())
root.bind("<BackSpace>", lambda e: back())
root.bind("<Escape>", lambda e: clear())
root.bind("<Key>", lambda e: press(e.char) if e.char in "0123456789.+-*/()^" else None)
root.mainloop()
