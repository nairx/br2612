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
recent_menu = Menu(menu_bar,tearoff=0)
recent_menu.add_command(label="file1.txt")
recent_menu.add_command(label="file2.txt")
recent_menu.add_command(label="file3.txt")
file_menu.add_cascade(label="Recent",menu=recent_menu)
menu_bar.add_cascade(label="File",menu=file_menu)

edit_menu = Menu(menu_bar,tearoff=0)
edit_menu.add_command(label="Undo")
edit_menu.add_command(label="Copy")
menu_bar.add_cascade(label="Edit",menu=edit_menu)

root.config(menu=menu_bar)
root.mainloop()