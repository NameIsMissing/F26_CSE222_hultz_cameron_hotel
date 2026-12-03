import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from PIL import Image, ImageTk

import gui.window_utilities as WinUtils

from application.account import Account

from gui.account_gui import AccountGUI
from gui.login_gui import LoginGUI
from gui.management_window import ManagementWindow

from data.hotel_data import HotelData
from data.reservation_data import ReservationData
from data.account_data import AccountData

BUTTON_CONFIG = {
    "bg": "#5A8CE7",
    "fg": "#FFFFFF",
    "activebackground": "#7EABFF",
    "activeforeground": "#FFFFFF",
    "disabledforeground": "#DDDDDD",
    "relief": "flat",
    "font": ("Arial", 12, "bold")
}

class MainWindow:
    def __init__(self):
        ### Window logic setup ###
        self.root = tk.Tk()

        WinUtils.setup_window(self.root, "Hotel Management System", 600, 400)
        WinUtils.row_col_configure(self.root, 6, 4)
        scale = self.root.winfo_screenheight() / 1080
        self.root.protocol("WM_DELETE_WINDOW", self.exit)
        self.root.configure(bg="#001C3F")

        ### Window layout setup ###
        title_label = tk.Label(self.root,
                               text="Rest-a-While Hotel",
                               bg="#001C3F",
                               fg="#FFFFFF",
                               font=("Arial", 36, "bold"))
        title_label.grid(row=0, column=0, columnspan=4)

        try:
            photo = Image.open("assets/hotel_exterior.jpg")
        except FileNotFoundError as e:
            messagebox.showerror("Error", "Failed to load hotel image.")
            photo = None

        if photo is not None:
            photo = photo.resize((int(600 * scale), int(400 * scale)))
            photo = ImageTk.PhotoImage(photo)
            self.hotel_photoimage = tk.Label(self.root, image=photo)
            self.hotel_photoimage.grid(row=0, column=0, rowspan=6, columnspan=4, **WinUtils.WIDGET_DEFAULTS)
            self.hotel_photoimage.lower()  # Send the image to the back
            self.hotel_image = photo

        self.button_frame = tk.Frame(self.root, bg="#001C3F")
        self.button_frame.grid(row=5, column=0, columnspan=4, sticky="nsew")
        WinUtils.row_col_configure(self.button_frame, 1, 4)
        
        self.login_button = tk.Button(self.button_frame,
                                      text="Login",
                                      command=self.login,
                                      **BUTTON_CONFIG)
        
        self.login_button.grid(row=0, column=0, **WinUtils.WIDGET_DEFAULTS)
        
        self.account_button = tk.Button(self.button_frame,
                                        text="Create Account",
                                        command=self.create_account,
                                        **BUTTON_CONFIG)
        
        self.account_button.grid(row=0, column=1, **WinUtils.WIDGET_DEFAULTS)

        self.credits_button = tk.Button(self.button_frame,
                                        text="Credits",
                                        command=self.credits,
                                        **BUTTON_CONFIG)
        
        self.credits_button.grid(row=0, column=2, **WinUtils.WIDGET_DEFAULTS)
        
        self.exit_button = tk.Button(self.button_frame,
                                     text="Exit",
                                     command=self.exit,
                                     **BUTTON_CONFIG)
        
        self.exit_button.grid(row=0, column=3, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

        tk.mainloop()

    def disable_buttons(self):
        self.account_button.config(state="disabled")
        self.login_button.config(state="disabled")
        self.credits_button.config(state="disabled")
        self.exit_button.config(state="disabled")

    def enable_buttons(self):
        self.account_button.config(state="normal")
        self.login_button.config(state="normal")
        self.credits_button.config(state="normal")
        self.exit_button.config(state="normal")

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

    def credits(self):
        pass

    # Data storage when closing
    def exit(self):
        AccountData.save_accounts()
        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()
        self.root.destroy()
