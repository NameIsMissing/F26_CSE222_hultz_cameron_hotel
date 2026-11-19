import tkinter as tk
from tkinter import ttk

import gui.window_utilities as WinUtils

from application.account import Account

from gui.account_gui import AccountGUI
from gui.login_gui import LoginGUI
from gui.management_window import ManagementWindow

from data.hotel_data import HotelData
from data.reservation_data import ReservationData
from data.account_data import AccountData

class MainWindow:
    def __init__(self):
        ### Window logic setup ###
        self.root = tk.Tk()

        WinUtils.setup_window(self.root, "Hotel Management System", 600, 400)
        WinUtils.row_col_configure(self.root, 3, 3)
        scale = self.root.winfo_screenheight() / 1080
        self.root.protocol("WM_DELETE_WINDOW", self.exit)

        ### Window layout setup ###
        tk.Label(self.root, text="Hotel Management System", font=("Helvetica", 16)).grid(
            row=0, column=1
        )
        
        self.login_button = ttk.Button(self.root, text="Login", command=self.login)
        self.login_button.grid(row=2, column=1, sticky="w", padx=(50 * scale))
        
        self.account_button = ttk.Button(self.root, text="Create Account", command=self.create_account)
        self.account_button.grid(row=2, column=1)
        
        self.exit_button = ttk.Button(self.root, text="Exit", command=self.exit)
        self.exit_button.grid(row=2, column=1, sticky="e", padx=(50 * scale))

        WinUtils.center_window(self.root)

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

        account = Account.get_active_account()

        if account is not None:
            self.root.withdraw()
            ManagementWindow(self)

        self.enable_buttons()
        

    def create_account(self):
        account_window = AccountGUI()
        self.disable_buttons()
        account_window.root.wait_window()
        self.enable_buttons()

    # Data storage when closing
    def exit(self):
        AccountData.save_accounts()
        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()
        self.root.destroy()
