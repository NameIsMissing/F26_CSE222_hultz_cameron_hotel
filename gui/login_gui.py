import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from application.account import Account

class LoginGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title("Account Login")

        # Adjusting window size based on screen resolution
        screen_height = self.root.winfo_screenheight()
        scale = screen_height / 1080
        window_height = int(200 * scale)
        window_width = int(400 * scale)

        self.root.geometry(f"{window_width}x{window_height}")
        self.root.resizable(False, False)

        for i in range(3):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)
        self.root.rowconfigure(3, weight=1)
        
        tk.Label(self.root, text="Login", font=("Helvetica", 16)).grid(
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
        self.password_entry.bind("<Return>", lambda event: self.attempt_login())


        ttk.Button(self.root, text="Cancel", command=self.root.destroy).grid(
            row=3, column=0, sticky="e"
        )

        
        ttk.Button(self.root, text="Login", command=self.attempt_login).grid(
            row=3, column=1
        )

    def clear_entry_boxes(self):
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.username_entry.focus_force()

    def attempt_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        for account in Account.account_list:
            if account.username == username:
                if account.authenticate(password):
                    Account.active_account = account
                    self.root.destroy()
                    return
                else:
                    messagebox.showerror("Error", "The password you entered is incorrect.", parent=self.root)
                    self.clear_entry_boxes()
                    return
                
        messagebox.showerror("Error", "No account exists with that username.", parent=self.root)
        self.clear_entry_boxes()

        
