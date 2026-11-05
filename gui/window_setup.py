import tkinter as tk

def setup_window(root: tk.Tk | tk.Toplevel, title: str, width: int, height: int):
    root.title(title)

    screen_height = root.winfo_screenheight()
    scale = screen_height / 1080
    window_height = int(height * scale)
    window_width = int(width * scale)

    root.geometry(f"{window_width}x{window_height}")
    root.resizable(False, False)

def row_col_configure(root: tk.Tk | tk.Toplevel | tk.LabelFrame, rows: int, cols: int):
    for i in range(rows):
        root.rowconfigure(i, weight=1)
    for j in range(cols):
        root.columnconfigure(j, weight=1)