from tkinter import *
window = Tk()
window.title("Event handler")
window.geometry("100x100")

def handler_keypress(event):
    print(event.char)

window.bind("<Key>", handler_keypress)

def handler_click(event):
    print("\n The button was clicked ")

btn = Button(tex "Click me", bg = "Red", fg = "Yellow")
btn.pack()
btn.bind("<Button-1>", handler_click)
window.mainloop()