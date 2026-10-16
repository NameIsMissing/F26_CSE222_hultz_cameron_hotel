import tkinter as tk
from tkinter import ttk

from application.account import Account
from gui.account_gui import AccountGUI
from gui.login_gui import LoginGUI

from data.account_data import AccountData
from gui.management_window import ManagementWindow

class MainWindow:
    def __init__(self):
        ### Window logic setup ###
        self.root = tk.Tk()
        self.root.title("Hotel Management System")

        # Adjusting window size based on screen resolution
        screen_height = self.root.winfo_screenheight()
        scale = screen_height / 1080
        window_height = int(400 * scale)
        window_width = int(600 * scale)

        self.root.geometry(f"{window_width}x{window_height}")
        self.root.resizable(False, False)

        self.root.protocol("WM_DELETE_WINDOW", self.exit)


        ### Window layout setup ###
        for i in range(3):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)

        tk.Label(self.root, text="Hotel Management System", font=("Helvetica", 16)).grid(
            row=0, column=1
        )
        
        self.login_button = ttk.Button(self.root, text="Login", command=self.login)
        self.login_button.grid(row=2, column=1, sticky="w", padx=(50 * scale))
        
        self.account_button = ttk.Button(self.root, text="Create Account", command=self.create_account)
        self.account_button.grid(row=2, column=1)
        
        self.exit_button = ttk.Button(self.root, text="Exit", command=self.exit)
        self.exit_button.grid(row=2, column=1, sticky="e", padx=(50 * scale))

        tk.mainloop()

    def disable_buttons(self):
        self.account_button.config(state="disabled")
        self.login_button.config(state="disabled")
        self.exit_button.config(state="disabled")

    def enable_buttons(self):
        self.account_button.config(state="enabled")
        self.login_button.config(state="enabled")
        self.exit_button.config(state="enabled")

    def login(self):
        login_window = LoginGUI()
        self.disable_buttons()
        login_window.root.wait_window()

        if Account.active_account is not None:
            print(f"Logged in as: {Account.active_account.username}")
            self.root.destroy()
            ManagementWindow()
        else:
            self.enable_buttons()
        

    def create_account(self):
        account_window = AccountGUI()
        self.disable_buttons()
        account_window.root.wait_window()
        self.enable_buttons()

    # Data storage when closing
    def exit(self):
        AccountData.store_accounts()
        self.root.destroy()
