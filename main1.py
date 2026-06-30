from tkinter import *
from tkinter import messagebox
root = Tk() 
root.title("Advertisement Scaner")
root.geometry("200x200")
def msg():
    messagebox.showwarning("Alert","Stop! Advertisemet Found")
button = Button(root, text='scan for Advertisement', command=msg)
button.place(x=40, y = 80)
root.mainloop()