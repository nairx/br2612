from tkinter import *
root = Tk()
root.title("My Application")
logo = PhotoImage(file="website.png")
root.iconphoto(True,logo)
root.geometry("800x400")

def greet():
    message.config(text="Hello World!")

label = Label(root,text="Welcome to Broadridge",font=("Arial",20),fg="white",bg="teal")
label.pack()
button = Button(root,text="Submit",font=("Arial",18),command=greet)
button.pack()
message = Label(root,font=("Arial",28))
message.pack()
root.mainloop()