from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Virus check")
root.geometry("300x300")

def msg():
    messagebox.showwarning("Stop!, A virus is detected in your computer")

btn = Button(root, text = " Scan for virus", command = msg, bg = "Cyan", fg = "yellow")
btn.place(x = 360, y = 360)

root.mainloop()
