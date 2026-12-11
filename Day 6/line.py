import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Draw Line on Canvas")
root.geometry("540x530")

def draw_line():
    try:
        x1 = int(entry_start_x.get())
        y1 = int(entry_start_y.get())
        x2 = int(entry_end_x.get())
        y2 = int(entry_end_y.get())

        if not (0 <= x1 <= 500 and 0 <= x2 <= 500 and 0 <= y1 <= 500 and 0 <= y2 <= 500):
            messagebox.showerror("Error", "Coordinate outside the canvas!")
            return

        canvas.create_line(x1, y1, x2, y2, fill="red", width=4)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric coordinates!")

canvas = tk.Canvas(root, width=500, height=400, bg="white", highlightthickness=1, highlightbackground="gray")
canvas.pack(pady=10)

input_frame = tk.Frame(root)
input_frame.pack(pady=5)

tk.Label(input_frame, text="Start X:").grid(row=0, column=0, padx=5, pady=3)
entry_start_x = tk.Entry(input_frame, width=10)
entry_start_x.grid(row=0, column=1, padx=5, pady=3)

tk.Label(input_frame, text="Start Y:").grid(row=0, column=2, padx=5, pady=3)
entry_start_y = tk.Entry(input_frame, width=10)
entry_start_y.grid(row=0, column=3, padx=5, pady=3)

tk.Label(input_frame, text="End X:").grid(row=1, column=0, padx=5, pady=3)
entry_end_x = tk.Entry(input_frame, width=10)
entry_end_x.grid(row=1, column=1, padx=5, pady=3)

tk.Label(input_frame, text="End Y:").grid(row=1, column=2, padx=5, pady=3)
entry_end_y = tk.Entry(input_frame, width=10)
entry_end_y.grid(row=1, column=3, padx=5, pady=3)

tk.Button(root, text="Draw Line", command=draw_line, width=15).pack(pady=5)

root.mainloop()