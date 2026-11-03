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

        for i in range(10):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)
        
        tk.Label(self.root, text="Logged in as: " + self.account.username, font=("Helvetica", 12)).grid(
            row=0, column=0, sticky="w", padx=(10 * scale)
        )

        self.sign_out_button = ttk.Button(self.root, text="Sign Out", command=self.sign_out)
        self.sign_out_button.grid(row=0, column=1)

        self.exit_button = ttk.Button(self.root, text="Exit", command=self.exit)
        self.exit_button.grid(row=0, column=2, sticky="e", padx=(10 * scale))

        # !!!!!!!!!!!!!! handle image issues !!!!!!!!!!!
        photo = Image.open("assets/hotel.png")
        photo = photo.resize((int(400 * scale), int(350 * scale)))
        photo = ImageTk.PhotoImage(photo)
        self.hotel_label = tk.Label(self.root, image=photo)
        self.hotel_label.grid(row=1, column=0, rowspan=10)
        self.hotel_image = photo

        self.floor_selector = tk.OptionMenu(self.root, tk.StringVar(value="Select Floor"), "Ground Floor", "Floor 2", "Floor 3")
        self.floor_selector.grid(row=1, column=1, columnspan=2, sticky="new", padx=(10 * scale), pady=(10 * scale))


        # Disable room selection buttons if they are not available.
        self.twin_room_button = tk.Radiobutton(self.root, text="Twin Room", value="TR")
        self.twin_room_button.grid(row=2, column=1, sticky="w")

        self.king_room_button = tk.Radiobutton(self.root, text="King Room", value="KR")
        self.king_room_button.grid(row=2, column=2, sticky="e")

        self.deluxe_king_button = tk.Radiobutton(self.root, text="Deluxe King Room", value="DR")
        self.deluxe_king_button.grid(row=3, column=1, sticky="w")

        self.corner_king_button = tk.Radiobutton(self.root, text="Corner King Room", value="CR")
        self.corner_king_button.grid(row=3, column=2, sticky="e")

        self.corner_suite_button = tk.Radiobutton(self.root, text="Corner Suite", value="CS")
        self.corner_suite_button.grid(row=4, column=1, sticky="w")

        

    def sign_out(self):
        Account.sign_out()
        self.root.destroy()
        self.main_window.root.deiconify()

    def exit(self):
        Account.store_accounts()
        self.root.destroy()
        self.main_window.root.destroy()
        