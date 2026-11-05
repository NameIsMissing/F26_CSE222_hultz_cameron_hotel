import tkinter as tk

SCREEN_HEIGHT: int

def setup_window(root: tk.Tk | tk.Toplevel, title: str, width: int, height: int):
    root.title(title)

    global SCREEN_HEIGHT
    SCREEN_HEIGHT = root.winfo_screenheight()
    scale = SCREEN_HEIGHT / 1080
    window_height = int(height * scale)
    window_width = int(width * scale)

    root.geometry(f"{window_width}x{window_height}")
    root.resizable(False, False)

def row_col_configure(root: tk.Tk | tk.Toplevel | tk.LabelFrame, rows: int, cols: int):
    for i in range(rows):
        root.rowconfigure(i, weight=1)
    for j in range(cols):
        root.columnconfigure(j, weight=1)

def center_window(root: tk.Tk | tk.Toplevel):
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    win_height = root.winfo_screenheight()
    win_width = root.winfo_screenwidth()
    x = (win_width // 2) - (width // 2)
    y = (win_height // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")

# Grid wrapper functions so I can use default values for padding and sticky
def grid(
        widget: tk.Widget,
        row: int,
        column: int,
        **kwargs
    ):

    widget.grid(row=row, column=column, **kwargs)

# First grid function isnt really needed but is there for consistency with this one.
def default_grid(
        widget: tk.Widget,
        row: int,
        column: int,
        **kwargs
    ):
    global SCREEN_HEIGHT
    padx = int(5 * (SCREEN_HEIGHT / 1080))
    pady = int(5 * (SCREEN_HEIGHT / 1080))

    widget.grid(row=row, column=column, sticky="nsew", padx=padx, pady=pady, **kwargs)