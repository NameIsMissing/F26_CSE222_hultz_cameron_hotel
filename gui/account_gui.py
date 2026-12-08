import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

import gui.window_utilities as WinUtils
from application.account import Account

from data.account_data import AccountData

class AccountGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "Account Creation", 500, 300)
        WinUtils.row_col_configure(self.root, 6, 3)

        scale = self.root.winfo_screenheight() / 1080

        tk.Label(self.root, text="Account Creation", font=("Helvetica", 16), **WinUtils.LABEL_CONFIG).grid(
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
        self.password_entry.bind("<Return>", lambda _: self.confirm_password_entry.focus_force())


        tk.Label(self.root, text="Confirm Password:", **WinUtils.LABEL_CONFIG).grid(row=3, column=0, sticky="e")
        self.confirm_password_entry = tk.Entry(self.root, show="*", justify="right")
        self.confirm_password_entry.grid(row=3, column=1)
        self.confirm_password_entry.bind("<Return>", lambda _: self.attempt_create_account())



        tk.Button(self.root, text="Cancel", command=self.root.destroy, **WinUtils.BUTTON_CONFIG).grid(
            row=4, column=0, sticky="e"
        )

        tk.Button(self.root, text="Create Account", command=self.attempt_create_account, **WinUtils.BUTTON_CONFIG).grid(
            row=4, column=1
        )

        tk.Label(self.root, text=
            "Password must be at least 9 characters long, containing at\n" \
            "least one uppercase letter, one lowercase letter, and one digit",
            **WinUtils.LABEL_CONFIG
        ).grid(row=5, column=0, columnspan=3)

        WinUtils.center_window(self.root)

    def clear_entry_boxes(self):
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.confirm_password_entry.delete(0, tk.END)
        self.username_entry.focus_force()

    def attempt_create_account(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if username == "":
            messagebox.showerror("Error", "An invalid username was entered.", parent=self.root)
            self.clear_entry_boxes()
            return

        if Account.is_username_taken(username):
            messagebox.showerror("Error", "An account already exists with that username.", parent=self.root)
            self.clear_entry_boxes()
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match.", parent=self.root)
            self.clear_entry_boxes()
            return

        if not Account.is_valid_password(password):
            messagebox.showerror("Error", "Password does not meet the required criteria.", parent=self.root)
            self.clear_entry_boxes()
            return

        Account(username, password)
        messagebox.showinfo("Success", "Account created successfully!", parent=self.root)

        AccountData.save_accounts()

        self.root.destroy()