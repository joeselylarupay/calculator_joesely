import tkinter as tk

def click_button(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Calculator")
root.geometry("220x260")

entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.pack(fill="both", padx=10, pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 0
col = 0

def create_command(btn_value):
    if btn_value == "=":
        return calculate
    else:
        
        def func():
            click_button(btn_value)
        return func

for btn in buttons:
    tk.Button(
        frame,
        text=btn,
        width=2,
        height=2,
        font=("Arial", 18),
        command=create_command(btn)
    ).grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

tk.Button(root, text="Clear", font=("Arial", 18), width=10, command=clear).pack(pady=10)

root.mainloop()