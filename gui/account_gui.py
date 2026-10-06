import tkinter as tk
from tkinter import ttk

from application.account import Account

class AccountGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title("Account Creation")
        
        # Adjusting window size based on screen resolution
        screen_height = self.root.winfo_screenheight()
        scale = screen_height / 1080
        window_height = int(300 * scale)
        window_width = int(500 * scale)

        self.root.geometry(f"{window_width}x{window_height}")
        self.root.resizable(False, False)

        for i in range(3):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)

        self.root.rowconfigure(3, weight=1)
        self.root.rowconfigure(4, weight=1)
        self.root.rowconfigure(5, weight=1)

        tk.Label(self.root, text="Account Creation", font=("Helvetica", 16)).grid(
            row=0, column=0, columnspan=3
        )

        tk.Label(self.root, text="Username:").grid(row=1, column=0, sticky="e")
        
        self.username_entry = tk.Entry(self.root)
        self.username_entry.grid(row=1, column=1)
        self.username_entry.focus_force()

        tk.Label(self.root, text="Password:").grid(row=2, column=0, sticky="e")
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.grid(row=2, column=1)

        tk.Label(self.root, text="Confirm Password:").grid(row=3, column=0, sticky="e")
        self.confirm_password_entry = tk.Entry(self.root, show="*")
        self.confirm_password_entry.grid(row=3, column=1)

        ttk.Button(self.root, text="Cancel", command=self.root.destroy).grid(
            row=4, column=0, sticky="e"
        )

        ttk.Button(self.root, text="Create Account", command=self.attempt_create_account).grid(
            row=4, column=1
        )

        tk.Label(self.root, text= \
            "Password must be at least 8 characters long, containing at least\none digit, uppercase letter, and a special character." \
        ).grid(row=5, column=0, columnspan=3)

    def attempt_create_account(self):
        pass
    