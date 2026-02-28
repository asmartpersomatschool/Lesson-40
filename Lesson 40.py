#Create a visual number pad interface using Tkinter! Students will learn to use nested loops, grid layout management, frames, and labels to build a phone-style number pad with organized rows and columns.
import tkinter as tk
root = tk.Tk()
root.title("Number Pad")
frame = tk.Frame(root)
frame.pack(padx=10, pady=10)
buttons = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#']
def on_click(char):
    print(f"Button {char} clicked")
for i, btn_text in enumerate(buttons):
    row = i // 3
    col = i % 3
    tk.Button(frame, text=btn_text, width=5, height=2,
              command=lambda x=btn_text: on_click(x)).grid(row=row, column=col)
root.mainloop()
#Create a user registration form with Tkinter! Students will learn to build a login interface with text input fields, password masking, button functionality, and message display. Perfect for understanding form creation and user interaction in GUI applications.
import tkinter as tk
from tkinter import messagebox

app = tk.Tk()
app.title("Registration Form")
tk.Label(app, text="Username").pack()
username_field = tk.Entry(app)
username_field.pack()

tk.Label(app, text="Password").pack()
password_field = tk.Entry(app, show="*")
password_field.pack()

def login():
    messagebox.showinfo("Login", "Attempting login...")
tk.Button(app, text="Login", command=login).pack(pady=10)
app.mainloop()