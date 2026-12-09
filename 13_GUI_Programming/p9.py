from tkinter import *
root = Tk()
root.geometry("800x600")
root.option_add("*Font","Arial 20")
text = Text(root,height=10,width=40)
text.pack()
def show():
    data = text.get("1.0",END)
    print(data)
button = Button(root,text="Submit",command=show)
button.pack()
root.mainloop()