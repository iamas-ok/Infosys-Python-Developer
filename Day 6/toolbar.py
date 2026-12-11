import tkinter as tk

def new_file():
    print("New file Created")

def open_file():
    print("file opened")

def save_file():
    print("file saved")

# create root window
root = tk.Tk()
root.title("Toolbar Example")
root.geometry("500x500")

# create frame
toolbar = tk.Frame(root, bd=2, relief= tk.RAISED)
toolbar.pack(side=tk.TOP, fill = tk.X)

new_button = tk.Button(toolbar, text="New", command=new_file)
new_button.pack(side=tk.LEFT,padx=2, pady=2)
open_button = tk.Button(toolbar, text="Open", command=open_file)
open_button.pack(side=tk.LEFT,padx=2, pady=2)
save_button = tk.Button(toolbar, text="Save", command=save_file)
save_button.pack(side=tk.LEFT,padx=2, pady=2)
root.mainloop()