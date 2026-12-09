from tkinter import * 
from tkinter import messagebox
root = Tk() 
root.title("My Application")
root.geometry("800x400")
def new():
    print("New File")
def exit():
    root.destroy()

def undo():
    # messagebox.showerror("Error","Invalid Input")
    # messagebox.showinfo("Information","Invalid Input")
    # messagebox.showwarning("Warning","Invalid Input")
    result = messagebox.askyesno("Confirm","Are you sure you want to delete?")
    if result:
        print("Deleted")
    else:
        print("Cancelled")

menu_bar = Menu(root)
file_menu = Menu(menu_bar,tearoff=0)
file_menu.add_command(label="New",command=new)
recent_menu = Menu(menu_bar,tearoff=0)
recent_menu.add_command(label="file1.txt")
recent_menu.add_command(label="file2.txt")
recent_menu.add_command(label="file3.txt")
file_menu.add_cascade(label="Recent",menu=recent_menu)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=exit)
menu_bar.add_cascade(label="File",menu=file_menu)

edit_menu = Menu(menu_bar,tearoff=0)
edit_menu.add_command(label="Undo",command=undo)
edit_menu.add_command(label="Copy")
menu_bar.add_cascade(label="Edit",menu=edit_menu)

root.config(menu=menu_bar)
root.mainloop()