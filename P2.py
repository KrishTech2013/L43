from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.geometry("650x650")
root.configure(bg="light blue")
root.title("Denomination Calculator")

upload = Image.open("app_img.jpg")
upload = upload.resize((300,400))   # fixed resize
image = ImageTk.PhotoImage(upload)
L1 = Label(root,image=image)
L1.place(relx=0.5,y=340,anchor=CENTER)

L2 = Label(root, text="Hey User, welcome to the app denomination calculator",
           bg="light blue" ,height = 5)
L2.pack()

def top():
    top = Toplevel()
    top.geometry("650x650")
    top.configure(bg = "light blue")

    L = Label(top,text = "Denomination Calculator", bg = "light blue")
    L.pack()

    E1 = Entry(top)
    E1.pack()

    result_label = Label(top, text="", bg="light blue", font=("Arial",12))
    result_label.pack()

    def calculate():
        amount = E1.get()
        if amount == "":
            result_label.config(text="Enter amount")
            return
        
        amount = int(amount)
        denominations = [500, 200, 100, 50, 20, 10, 5, 2, 1]
        result = ""

        for note in denominations:
            count = amount // note
            if count > 0:
                result += f"₹{note} x {count}\n"
                amount = amount % note

        result_label.config(text=result)

    B1 = Button(top,text = "Click to Calculate",
                bg = "light blue", command=calculate)
    B1.pack()

B1 = Button(text = "Go to app", command=top)
B1.pack()

root.mainloop()
