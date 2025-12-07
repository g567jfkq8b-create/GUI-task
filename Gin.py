import tkinter as tk
from tkinter import messagebox

def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("خطأ", "لا يمكن القسمة على صفر!")
                return
            result = num1 / num2
        result_label.config(text=f"النتيجة: {result}")
    except ValueError:
        messagebox.showerror("خطأ", "ادخل أرقام صحيحة!")

root = tk.Tk()
root.title("آلة حاسبة بسيطة")
root.geometry("300x250")

entry1 = tk.Entry(root)
entry1.pack(pady=10)
entry2 = tk.Entry(root)
entry2.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

buttons = ["+", "-", "*", "/"]
for b in buttons:
    tk.Button(frame, text=b, width=5, command=lambda op=b: calculate(op)).pack(side="left", padx=5)

result_label = tk.Label(root, text="النتيجة: ", font=("Helvetica", 14))
result_label.pack(pady=20)

root.mainloop()
