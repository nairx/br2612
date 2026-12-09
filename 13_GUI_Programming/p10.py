from tkinter import *
root = Tk()
root.geometry("800x600")
root.option_add("*Font","Arial 20")
listbox = Listbox(root,selectmode=MULTIPLE)
listbox.insert(END,"Python")
listbox.insert(END,"Java")
listbox.insert(END,"MERN")
listbox.insert(END,"Data Science")
listbox.pack()
def show():
    selection = listbox.curselection()
    for index in selection:
        value = listbox.get(selection[index])
        print(value)
Button(root,text="Submit",command=show).pack()
root.mainloop()




# from tkinter import *
# root = Tk()
# root.geometry("800x600")
# root.option_add("*Font","Arial 20")
# listbox = Listbox(root)
# listbox.insert(END,"Python")
# listbox.insert(END,"Java")
# listbox.insert(END,"MERN")
# listbox.insert(END,"Data Science")
# listbox.pack()
# def show():
#     selection = listbox.curselection()
#     if selection:
#         value = listbox.get(selection[0])
#         print(value)
# Button(root,text="Submit",command=show).pack()
# root.mainloop()