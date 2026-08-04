import tkinter as tk

expression = ""


def press(key):
    global expression
    expression += str(key)
    entry_var.set(expression)


def clear():
    global expression
    expression = ""
    entry_var.set("")


def equal():
    global expression
    try:
        result = str(eval(expression))
        entry_var.set(result)
        expression = result
    except:
        entry_var.set("Error")
        expression = ""


root = tk.Tk()
root.title("Calculator by Negin")
root.geometry("300x400")

entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var, font=(
    'Arial', 20), bd=10, justify='right')
entry.pack(fill='both', ipadx=8, ipady=15)

buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for char in row:
        def action(x=char): return equal() if x == '=' else press(x)
        tk.Button(frame, text=char, font=('Arial', 18), command=action).pack(
            side='left', expand=True, fill='both')

tk.Button(root, text='Clear', font=('Arial', 18),
          command=clear, bg='red', fg='white').pack(fill='both')

root.mainloop()
