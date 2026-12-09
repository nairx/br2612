from tkinter import *
root = Tk()
root.geometry("800x600")
root.option_add("*Font","Arial 20")
def show():
    print("Python",python.get())
    print("Java",java.get())
python = BooleanVar()
java = BooleanVar()
Checkbutton(root,text="Python",variable=python,padx=50,pady=10).pack()
Checkbutton(root,text="Java",variable=java).pack()

Button(root,text="Submit",command=show).pack()
root.mainloop()