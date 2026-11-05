import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk

import gui.window_setup as WinUtils
from application.account import Account

from gui.new_booking_gui import NewBookingGUI
from gui.edit_booking_gui import EditBookingGUI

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

        WinUtils.setup_window(self.root, "Hotel Management System", 600, 400)
        WinUtils.row_col_configure(self.root, 10, 3)
        self.root.protocol("WM_DELETE_WINDOW", self.exit)
        scale = self.root.winfo_screenheight() / 1080
        
        tk.Label(self.root, text="Logged in as: " + self.account.username, font=("Helvetica", 12)).grid(
            row=0, column=0, sticky="w", padx=(10 * scale)
        )

        self.sign_out_button = ttk.Button(self.root, text="Sign Out", command=self.sign_out)
        self.sign_out_button.grid(row=0, column=1, sticky="nsew", pady=10, padx=10)

        self.exit_button = ttk.Button(self.root, text="Exit", command=self.exit)
        self.exit_button.grid(row=0, column=2, sticky="nsew", pady=10, padx=10)

        try:
            photo = Image.open("assets/hotel.png")
        except FileNotFoundError as e:
            print(f"Error loading image: {e}")
            photo = None

        if photo is not None:
            photo = photo.resize((int(400 * scale), int(350 * scale)))
            photo = ImageTk.PhotoImage(photo)
            self.hotel_label = tk.Label(self.root, image=photo)
            self.hotel_label.grid(row=1, column=0, rowspan=10, padx=10, pady=10)
            self.hotel_image = photo

        self.selected_floor = tk.StringVar(value="Select Floor")

        self.floor_selector = tk.OptionMenu(self.root, self.selected_floor, "Ground Floor", "Floor 2", "Floor 3", command=self.floor_change)
        self.floor_selector.grid(row=1, column=1, columnspan=2, sticky="new", padx=10)

        self.selected_room_type = tk.StringVar(value="Select Room Type")

        # Disable room selection buttons if they are not available for selected floor
        self.twin_room_selector = tk.Radiobutton(self.root, text="Twin Room", value="TR", variable=self.selected_room_type, state="disabled")
        self.twin_room_selector.grid(row=2, column=1, columnspan=2, sticky="w")

        self.king_room_selector = tk.Radiobutton(self.root, text="King Room", value="KR", variable=self.selected_room_type, state="disabled")
        self.king_room_selector.grid(row=3, column=1, columnspan=2, sticky="w")

        self.deluxe_king_selector = tk.Radiobutton(self.root, text="Deluxe King Room", value="DR", variable=self.selected_room_type, state="disabled")
        self.deluxe_king_selector.grid(row=4, column=1, columnspan=2, sticky="w")

        self.corner_king_selector = tk.Radiobutton(self.root, text="Corner King Room", value="CR", variable=self.selected_room_type, state="disabled")
        self.corner_king_selector.grid(row=5, column=1, columnspan=2, sticky="w")

        self.corner_suite_selector = tk.Radiobutton(self.root, text="Corner Suite", value="CS", variable=self.selected_room_type, state="disabled")
        self.corner_suite_selector.grid(row=6, column=1, columnspan=2, sticky="w")

        self.book_button = ttk.Button(self.root, text="Book New Room", command=self.new_booking)
        self.book_button.grid(row=7, column=1, columnspan=2, sticky="nsew", pady=10, padx=10)

        self.edit_booking_button = ttk.Button(self.root, text="Edit Existing Booking", command=self.edit_booking)
        self.edit_booking_button.grid(row=8, column=1, columnspan=2, sticky="nsew", pady=10, padx=10)

    def floor_change(self, floor):
        self.selected_floor.set(floor)
        print(floor)

        # update room type availability based on selected floor will do this later
        self.disable_room_type("ALL")
        self.enable_room_type("ALL")
        
    def enable_room_type(self, room_type):
        if room_type == "ALL":
            self.twin_room_selector.config(state="normal")
            self.king_room_selector.config(state="normal")
            self.deluxe_king_selector.config(state="normal")
            self.corner_king_selector.config(state="normal")
            self.corner_suite_selector.config(state="normal")
        elif room_type == "TR":
            self.twin_room_selector.config(state="normal")
        elif room_type == "KR":
            self.king_room_selector.config(state="normal")
        elif room_type == "DR":
            self.deluxe_king_selector.config(state="normal")
        elif room_type == "CR":
            self.corner_king_selector.config(state="normal")
        elif room_type == "CS":
            self.corner_suite_selector.config(state="normal")

    def disable_room_type(self, room_type):
        if room_type == "ALL":
            self.twin_room_selector.config(state="disabled")
            self.king_room_selector.config(state="disabled")
            self.deluxe_king_selector.config(state="disabled")
            self.corner_king_selector.config(state="disabled")
            self.corner_suite_selector.config(state="disabled")
        elif room_type == "TR":
            self.twin_room_selector.config(state="disabled")
        elif room_type == "KR":
            self.king_room_selector.config(state="disabled")
        elif room_type == "DR":
            self.deluxe_king_selector.config(state="disabled")
        elif room_type == "CR":
            self.corner_king_selector.config(state="disabled")
        elif room_type == "CS":
            self.corner_suite_selector.config(state="disabled")

    def new_booking(self):
        floor = self.selected_floor.get()
        room = self.selected_room_type.get()

        if floor == "Select Floor":
            messagebox.showerror("Error", "Please select a floor.")
            return
        if room == "Select Room Type":
            messagebox.showerror("Error", "Please select a room type.")
            return
        
        NewBookingGUI(room, floor)

    def edit_booking(self):
        EditBookingGUI()

    def sign_out(self):
        Account.sign_out()
        self.root.destroy()
        self.main_window.root.deiconify()

    def exit(self):
        Account.store_accounts()
        self.root.destroy()
        self.main_window.root.destroy()
        