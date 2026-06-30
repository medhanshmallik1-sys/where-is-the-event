from tkinter import *
window = Tk()
window.title("event Handeler")
window.geometry("100x100")
def handel_keypress(event):
    """Print the charecter asosiated with the key pressed"""
    print(event.char)
    window.bind("<key>",handel_keypress)
def handel_click(event):
    print("\nThe button was clicked!")
button = Button(text="click me!")
button.pack()
button.bind("<Button-1>",handel_click)
window.mainloop()