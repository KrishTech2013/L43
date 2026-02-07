from tkinter import *

Window = Tk()
Window.geometry("300x400")
Window.title("Main")

def Top():
    top = Toplevel()
    top.geometry("300x400")
    top.title("Top level")
    L2 = Label(master=top,text = "this is the top level")
    L2.pack()
    top.mainloop()


L1 = Label(text="Top level opener")
B1 = Button(text="click to open top level", command = Top)
L1.pack()
B1.pack()
Window.mainloop()

