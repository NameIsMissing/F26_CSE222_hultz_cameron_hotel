import tkinter as tk
from tkinter import ttk

from gui.account_gui import AccountGUI
from gui.login_gui import LoginGUI

class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Hotel Management System")
        self.root.geometry("600x400")
        self.root.resizable(False, False)

        for i in range(3):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)

        tk.Label(self.root, text="Hotel Management System", font=("Helvetica", 16)).grid(
            row=0, column=1
        )
        
        self.login_button = ttk.Button(self.root, text="Login", command=self.login)
        self.login_button.grid(row=2, column=1, sticky="w", padx=50)
        
        self.account_button = ttk.Button(self.root, text="Create Account", command=self.create_account)
        self.account_button.grid(row=2, column=1)
        
        ttk.Button(self.root, text="Exit", command=self.root.quit).grid(
            row=2, column=1, sticky="e", padx=50
        )

        tk.mainloop()

    def login(self):
        login_window = LoginGUI()

        self.account_button.config(state="disabled")
        self.login_button.config(state="disabled")

        login_window.root.wait_window()

        self.account_button.config(state="enabled")
        self.login_button.config(state="enabled")

    def create_account(self):
        account_window = AccountGUI()

        self.account_button.config(state="disabled")
        self.login_button.config(state="disabled")

        account_window.root.wait_window()

        self.account_button.config(state="enabled")
        self.login_button.config(state="enabled")
