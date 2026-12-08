#Login Form
from tkinter import *
 
 
def login():
    username = username_entry.get()
    password = password_entry.get()
 
    if username == "admin" and password == "1234":
        message.config(text="Welcome")
    else:
        message.config(text="Access denied")
 
 
root = Tk()
root.title("Broadridge Login")
root.geometry("380x240")
 
Label(root, text="Broadridge Login", font=("Arial", 20), fg="white", bg="teal").place(x=0, y=20, relwidth=1)
 
Label(root, text="Username:", font=("Arial", 12)).place(x=40, y=70)
username_entry = Entry(root, font=("Arial", 12))
username_entry.place(x=140, y=70)
 
Label(root, text="Password:", font=("Arial", 12)).place(x=40, y=110)
password_entry = Entry(root, font=("Arial", 12), show="*")
password_entry.place(x=140, y=110)
 
Button(root, text="Login", font=("Arial", 12), command=login).place(x=140, y=150)
 
message = Label(root, font=("Arial", 12))
message.place(x=140, y=190)
 
root.mainloop()