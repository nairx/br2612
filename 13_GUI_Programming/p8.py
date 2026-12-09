from tkinter import *
from tkinter import ttk
root = Tk()
root.geometry("800x600")
root.option_add("*Font","Arial 20")
courses = ["Python","Java","AIML"]
def show():
    print(combo.get())
combo = ttk.Combobox(root,values=courses)
combo.pack()
Button(root,text="Submit",command=show).pack()
root.mainloop()