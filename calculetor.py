import tkinter as tk

def press(key):
    entry.insert(tk.END, key)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def clear():
    entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, width=20, font=("Arial", 18), bd=8, relief="ridge")
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    '7', '8', '9', '/',  
    '4', '5', '6', '*',  
    '1', '2', '3', '-',  
    '0', 'C', '=', '+'
]

row, col = 1, 0
for btn in buttons:
    action = lambda x=btn: press(x) if x not in ("=", "C") else calculate() if x == "=" else clear()
    tk.Button(root, text=btn, width=5, height=2, font=("Arial", 18), command=action).grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()

