from tkinter import *
root = Tk()
root.geometry("800x600")
root.option_add("*Font","Arial 20")
gender = StringVar(value=0)
def show():
    print(gender.get())
Radiobutton(root,text="Male",variable=gender,value="Male").pack()
Radiobutton(root,text="Female",variable=gender,value="Female").pack()
Button(root,text="Submit",command=show).pack()
root.mainloop()