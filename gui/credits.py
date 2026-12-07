import tkinter as tk

import gui.window_utilities as WinUtils

class CreditsWindow:
    def __init__(self):
        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "Credits", 400, 300)
        WinUtils.row_col_configure(self.root, 4, 1)

        tk.Label(self.root, text="Credits", font=("Helvetica", 16)).grid(
            row=0, column=0, **WinUtils.WIDGET_DEFAULTS
        )

        tk.Label(self.root, text="Developer: Cameron Hultz").grid(
            row=1, column=0, **WinUtils.WIDGET_DEFAULTS
        )

        tk.Label(self.root, text="Hotel Exterior Image:\nbuzbuzzer - IStock").grid(
            row=2, column=0, **WinUtils.WIDGET_DEFAULTS
        )

        tk.Label(self.root, text="Open Source:\nhttps://github.com/NameIsMissing/\nF26_CSE222_hultz_cameron_hotel").grid(
            row=3, column=0, **WinUtils.WIDGET_DEFAULTS
        )
        