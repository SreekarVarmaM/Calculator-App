import tkinter as tk

root = tk.Tk()

root.title("My Calculator Application")
root.geometry("400x300")

label = tk.Label(root, text="Hello, welcome to the GUI!")
label.pack()  # adds the widget to the window with a simple layout

root.mainloop()