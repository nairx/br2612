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
label.grid(row=0,column=0)

entry = Entry(root,font=("Arial",18))
entry.grid(row=1,column=0,pady=10,sticky="w")

button = Button(root,text="Submit",font=("Arial",18),command=greet)
button.grid(row=2,column=0,sticky="w")

message = Label(root,font=("Arial",28))
message.grid(row=3,column=0,pady=20,sticky="w")
root.mainloop()