import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

import gui.window_utilities as WinUtils
from application.account import Account

class LoginGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "Account Login", 400, 200)
        WinUtils.row_col_configure(self.root, 4, 3)
        scale = self.root.winfo_screenheight() / 1080
        
        tk.Label(self.root, text="Login", font=("Helvetica", 16), **WinUtils.LABEL_CONFIG).grid(
            row=0, column=0, columnspan=3
        )

        tk.Label(self.root, text="Username:", **WinUtils.LABEL_CONFIG).grid(row=1, column=0, sticky="e")

        self.username_entry = tk.Entry(self.root, justify="right")
        self.username_entry.grid(row=1, column=1)
        self.username_entry.focus_force()
        self.username_entry.bind("<Return>", lambda _: self.password_entry.focus_force())


        tk.Label(self.root, text="Password:", **WinUtils.LABEL_CONFIG).grid(row=2, column=0, sticky="e")

        self.password_entry = tk.Entry(self.root, show="*", justify="right")
        self.password_entry.grid(row=2, column=1)
        self.password_entry.bind("<Return>", lambda _: self.attempt_login())



        tk.Button(self.root, text="Cancel", command=self.root.destroy, **WinUtils.BUTTON_CONFIG).grid(
            row=3, column=0, sticky="e"
        )

        
        tk.Button(self.root, text="Login", command=self.attempt_login, **WinUtils.BUTTON_CONFIG).grid(
            row=3, column=1
        )

        WinUtils.center_window(self.root)

    def clear_entry_boxes(self):
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.username_entry.focus_force()

    def attempt_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        success = Account.authenticate(username, password)

        if success:
            self.root.destroy()
        else:
            messagebox.showerror("Error", "The username or password you entered is incorrect.", parent=self.root)
            self.clear_entry_boxes()