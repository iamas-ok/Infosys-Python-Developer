import tkinter as tk

root = tk.Tk()
canvas = tk.Canvas(root, width=500, height=500, bg="white")
canvas.pack()

canvas.create_line(100, 100, 200, 200, fill="red", width=5)
canvas.create_rectangle(100, 200, 300, 300, outline="black", fill="green", width=5)
canvas.create_oval(100, 300, 400, 400, outline="green", fill="blue", width=5)

root.mainloop()