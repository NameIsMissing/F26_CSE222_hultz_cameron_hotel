import tkinter as tk
from tkinter import messagebox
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
        self.username_entry = tk.Entry(self.root, justify="right")
        self.username_entry.grid(row=1, column=1)
        self.username_entry.focus_force()
        self.username_entry.bind("<Return>", lambda event: self.password_entry.focus_force())


        tk.Label(self.root, text="Password:").grid(row=2, column=0, sticky="e")
        self.password_entry = tk.Entry(self.root, show="*", justify="right")
        self.password_entry.grid(row=2, column=1)
        self.password_entry.bind("<Return>", lambda event: self.confirm_password_entry.focus_force())


        tk.Label(self.root, text="Confirm Password:").grid(row=3, column=0, sticky="e")
        self.confirm_password_entry = tk.Entry(self.root, show="*", justify="right")
        self.confirm_password_entry.grid(row=3, column=1)
        self.confirm_password_entry.bind("<Return>", lambda event: self.attempt_create_account())


        ttk.Button(self.root, text="Cancel", command=self.root.destroy).grid(
            row=4, column=0, sticky="e"
        )

        ttk.Button(self.root, text="Create Account", command=self.attempt_create_account).grid(
            row=4, column=1
        )

        tk.Label(self.root, text= \
            "Password must be at least 9 characters long, containing at least\none digit, uppercase letter, and a special character." \
        ).grid(row=5, column=0, columnspan=3)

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
        self.root.destroy()