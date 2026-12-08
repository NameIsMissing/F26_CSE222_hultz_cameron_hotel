import tkinter as tk
from tkinter import messagebox

from PIL import Image, ImageTk

from application.account import Account
from application.reservation import Reservation

import gui.window_utilities as WinUtils
from gui.account_gui import AccountGUI
from gui.login_gui import LoginGUI
from gui.management_window import ManagementWindow
from gui.credits import CreditsWindow

from data.hotel_data import HotelData
from data.reservation_data import ReservationData
from data.account_data import AccountData

class MainWindow:
    def __init__(self):
        ### Window logic setup ###
        self.root = tk.Tk()

        WinUtils.setup_window(self.root, "Hotel Management System", 600, 400)

        scale = self.root.winfo_screenheight() / 1080
        self.root.protocol("WM_DELETE_WINDOW", self.exit)
        self.root.configure(bg="#001C3F")

        ### Window layout setup ###
        top_frame = tk.Frame(self.root, width=int(600 * scale), height=int(320 * scale), bg="#001C3F")
        top_frame.grid(row=0, column=0, sticky="nsew")
        top_frame.grid_propagate(False)

        button_frame = tk.Frame(self.root, width=int(600 * scale), height=int(80 * scale), bg="#001C3F")
        button_frame.grid(row=1, column=0, sticky="nsew")
        button_frame.grid_propagate(False)
        WinUtils.row_col_configure(button_frame, 1, 4)

        title_label = tk.Label(top_frame,
                               text="Rest-a-While Hotel",
                               bg="#001C3F",
                               fg="#FFFFFF",
                               font=("Arial", 36, "bold"))
        title_label.grid(row=0, column=0, sticky="n", pady=20)

        try:
            photo = Image.open("assets/hotel_exterior.jpg")
        except FileNotFoundError as e:
            messagebox.showerror("Error", "Failed to load hotel image.")
            photo = None

        if photo is not None:
            photo = photo.resize((int(594 * scale), int(320 * scale)))
            photo = ImageTk.PhotoImage(photo)
            self.hotel_photoimage = tk.Label(top_frame, image=photo, borderwidth=0)
            self.hotel_photoimage.grid(row=0, column=0, **WinUtils.WIDGET_DEFAULTS)
            self.hotel_photoimage.lower()  # Send the image to the back
            self.hotel_image = photo



        button_options = [
            {"text": "Login", "command": self.login},
            {"text": "Create\nAccount", "command": self.create_account},
            {"text": "Credits", "command": self.credits},
            {"text": "Example\nData", "command": Reservation.example_data},
            {"text": "Exit", "command": self.exit}
        ]

        self.buttons = []

        for i, button in enumerate(button_options):
            btn = tk.Button(button_frame,
                            text=button["text"],
                            command=button["command"],
                            **WinUtils.BUTTON_CONFIG)
            btn.config(font=("Arial", 12, "bold"))

            btn.grid(row=0, column=i, ipadx=20, **WinUtils.WIDGET_DEFAULTS)

            self.buttons.append(btn)

        self.buttons[4].config(bg="#E91D19", activebackground="#DF483A")  # Exit button red

        WinUtils.center_window(self.root)

        self.hotel_photoimage.lower()

        tk.mainloop()

    def disable_buttons(self):
        for button in self.buttons:
            button.config(state="disabled")

    def enable_buttons(self):
        for button in self.buttons:
            button.config(state="normal")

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
        credits_window = CreditsWindow()
        self.disable_buttons()
        credits_window.root.wait_window()
        self.enable_buttons()

    # Data storage when closing
    def exit(self):
        AccountData.save_accounts()
        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()
        self.root.destroy()
