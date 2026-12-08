import tkinter as tk
from typing import TypedDict
import typing

class _padding(TypedDict):
    padx: int
    pady: int

# Temp window used to get the screen height because for some reason tkinter doesn't
# let you get the height without it thats kinda dumn but ok
root = tk.Tk()
SCREEN_HEIGHT = root.winfo_screenheight()
scale = SCREEN_HEIGHT / 1080
root.destroy()

# Default padding values that are correctly scaled. 
PADX = int(3 * scale)
PADY = int(3 * scale)

# Packed for use in .grid
PADDING: _padding = {
    "padx": PADX,
    "pady": PADY
}

# Optional default of nsew for sticky
WIDGET_DEFAULTS = {
    **PADDING,
    "sticky": "nsew"
}

LABEL_CONFIG: dict[str, typing.Any] = {
    "bg": "#123456",
    "fg": "#FFFFFF",
}

BUTTON_CONFIG: dict[str, typing.Any] = {
    "bg": "#3375B7",
    "activebackground": "#5A8CE7",
    "fg": "#FFFFFF",
    "activeforeground": "#FFFFFF",
    "disabledforeground": "#BBBBBB",
    "highlightthickness": 0,
    "borderwidth": 0,
    "relief": "flat"
}

BG_COLOR = "#123456"

BG_COLOR_LIGHT = "#1A4D80"

BG_COLOR_DARK = "#0D1F33"

TEXT_COLOR = "#FFFFFF"

def setup_window(root: tk.Tk | tk.Toplevel, title: str, width: int, height: int):
    root.title(title)
    root.config(bg=BG_COLOR)

    global SCREEN_HEIGHT
    scale = SCREEN_HEIGHT / 1080
    window_height = int(height * scale)
    window_width = int(width * scale)

    root.geometry(f"{window_width}x{window_height}")
    root.resizable(False, False)

    center_window(root)

def row_col_configure(root: tk.Tk | tk.Toplevel | tk.LabelFrame | tk.Frame, rows: int, cols: int):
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