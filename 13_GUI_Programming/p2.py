from tkinter import *
root = Tk()
root.title("My Application")
logo = PhotoImage(file="website.png")
root.iconphoto(True,logo)
root.geometry("800x400")

def greet():
    name = entry.get()
    message.config(text=f"Hello {name}!")
    entry.delete(0,END)

label = Label(root,text="Welcome to Broadridge",font=("Arial",20),fg="white",bg="teal")
label.pack(pady=20)

entry = Entry(root,font=("Arial",18))
entry.pack(pady=20)

button = Button(root,text="Submit",font=("Arial",18),command=greet)
button.pack(pady=20)
message = Label(root,font=("Arial",28))
message.pack(pady=20)
root.mainloop()