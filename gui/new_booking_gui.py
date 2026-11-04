import tkinter as tk

import gui.window_setup as WinUtils

class NewBookingGUI:
    def __init__(self, type: str, floor: str):
        self.room_type = type
        self.floor = floor

        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "New Booking", 400, 200)
        WinUtils.row_col_configure(self.root, 3, 3)
        scale = self.root.winfo_screenheight() / 1080
        