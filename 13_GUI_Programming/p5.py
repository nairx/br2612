from tkinter import * 
root = Tk() 
root.title("My Application")
root.geometry("800x400")

def new():
    print("New File")

def exit():
    root.destroy()

menu_bar = Menu(root)
file_menu = Menu(menu_bar,tearoff=0)
file_menu.add_command(label="New",command=new)
file_menu.add_command(label="Exit",command=exit)
menu_bar.add_cascade(label="File",menu=file_menu)
root.config(menu=menu_bar)
root.mainloop()