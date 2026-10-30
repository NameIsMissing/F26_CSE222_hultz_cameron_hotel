import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

from application.account import Account

class ManagementWindow:
    def __init__(self, main_window):
        # Check if the user is logged in first, if not the management window shouldnt appear
        self.account = Account.get_active_account()

        if self.account is None:
            self.sign_out()
            return

        # Need a reference to the sign-in window so it can be re-enabeld at some point
        self.main_window = main_window

        ### Window logic setup ###
        self.root = tk.Toplevel()
        self.root.title("Hotel Management System")

        # Adjusting window size based on screen resolution
        screen_height = self.root.winfo_screenheight()
        scale = screen_height / 1080
        window_height = int(400 * scale)
        window_width = int(600 * scale)

        self.root.geometry(f"{window_width}x{window_height}")
        self.root.resizable(False, False)

        self.root.protocol("WM_DELETE_WINDOW", self.exit)

        for i in range(3):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)
        
        tk.Label(self.root, text="Logged in as: " + self.account.username, font=("Helvetica", 12)).grid(
            row=0, column=0, sticky="w", padx=(10 * scale)
        )

        self.sign_out_button = ttk.Button(self.root, text="Sign Out", command=self.sign_out)
        self.sign_out_button.grid(row=0, column=1)

        self.exit_button = ttk.Button(self.root, text="Exit", command=self.exit)
        self.exit_button.grid(row=0, column=2, sticky="e", padx=(10 * scale))

        # handle image issues
        photo = Image.open("assets/hotel.png")
        photo = photo.resize((int(400 * scale), int(350 * scale)))
        photo = ImageTk.PhotoImage(photo)
        self.hotel_label = tk.Label(self.root, image=photo)
        self.hotel_label.grid(row=1, column=0)
        self.hotel_image = photo
        

    def sign_out(self):
        Account.sign_out()
        self.root.destroy()
        self.main_window.root.deiconify()

    def exit(self):
        Account.store_accounts()
        self.root.destroy()
        self.main_window.root.destroy()
        