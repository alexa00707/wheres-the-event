from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Warning", "stop!this is a virus found")
button = Button(root, text="scan the virus", command=msg)
button.place(x=40, y=80)

root.mainloop()