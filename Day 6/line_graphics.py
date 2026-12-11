import tkinter as tk
root = tk.Tk()
root.title("line Example")
root.geometry("500x500")
canvas = tk.Canvas(root, height=500, width=500)
canvas.pack()

canvas.create_line(0, 0, 100, 100, fill="red", width=5)
canvas.create_line(100, 0, 100, 100, fill="green", width=5)


root.mainloop()