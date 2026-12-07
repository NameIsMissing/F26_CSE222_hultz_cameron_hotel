import tkinter as tk

import gui.window_utilities as WinUtils

class ChatbotWindow:
    def __init__(self):
        self.root = tk.Toplevel()

        WinUtils.setup_window(self.root, "Chatbot", 400, 300)
        self.root.protocol("WM_DELETE_WINDOW", self.exit)

        self.root.rowconfigure(0, weight=5)
        self.root.rowconfigure(1, weight=1)

        self.root.columnconfigure(0, weight=1)

        tk.Entry(self.root).grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)

    def exit(self):
        self.root.destroy()
        