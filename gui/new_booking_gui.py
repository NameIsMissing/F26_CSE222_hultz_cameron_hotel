import tkinter as tk
from tkcalendar import DateEntry
import re

import gui.window_setup as WinUtils

ROOM_TYPES = {
    "KR": {"name": "King Room", "price": 59},
    "TR": {"name": "Twin Room", "price": 69},
    "DR": {"name": "Deluxe King Room", "price": 75},
    "CR": {"name": "Corner King Room", "price": 90},
    "CS": {"name": "Corner Suite", "price": 110}
}

class NewBookingGUI:
    def __init__(self, type: str, floor: str):
        self.room_type = type
        self.floor = floor

        if self.room_type not in ROOM_TYPES:
            raise ValueError(f"Invalid room type: {self.room_type}")
            

        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "New Booking", 600, 400)
        WinUtils.center_window(self.root)
        WinUtils.row_col_configure(self.root, 4, 4)
        self.root.rowconfigure(2, weight=0)
        scale = self.root.winfo_screenheight() / 1080

        # Personal info section
        self.personal_info = tk.LabelFrame(self.root, text="Personal Information")
        self.personal_info.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        WinUtils.row_col_configure(self.personal_info, 2, 4)

        self.first_name_label = tk.Label(self.personal_info, text="First Name:")
        self.first_name_label.grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.first_name_entry = tk.Entry(self.personal_info, width=15)
        self.first_name_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        self.first_name_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.first_name_entry.bind("<Return>", lambda event: self.last_name_entry.focus_force())
        self.first_name_entry.focus_force()

        self.last_name_label = tk.Label(self.personal_info, text="Last Name:")
        self.last_name_label.grid(row=0, column=2, padx=10, pady=10, sticky="e")
        self.last_name_entry = tk.Entry(self.personal_info, width=15)
        self.last_name_entry.grid(row=0, column=3, padx=10, pady=10, sticky="w")
        self.last_name_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.last_name_entry.bind("<Return>", lambda event: self.email_entry.focus_force())

        self.email_label = tk.Label(self.personal_info, text="Email:")
        self.email_label.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.email_entry = tk.Entry(self.personal_info, width=15)
        self.email_entry.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        self.email_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.email_entry.bind("<Return>", lambda event: self.phone_entry.focus_force())

        self.phone_label = tk.Label(self.personal_info, text="Phone Number:\n(111)-111-1111")
        self.phone_label.grid(row=1, column=2, padx=10, pady=10, sticky="e")
        self.phone_entry = tk.Entry(self.personal_info, width=15)
        self.phone_entry.grid(row=1, column=3, padx=10, pady=10, sticky="w")
        self.phone_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.phone_entry.bind("<Return>", lambda event: self.check_in_date.focus_force())

        # Room info section
        self.room_info = tk.LabelFrame(self.root, text="Room Information")
        self.room_info.grid(row=1, column=2, columnspan=2, padx=10, pady=10, sticky="nsew")
        WinUtils.row_col_configure(self.room_info, 2, 2)

        self.floor_label = tk.Label(self.room_info, text="Floor:")
        self.floor_label.grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.floor_entry = tk.Entry(self.room_info, width=15)
        self.floor_entry.insert(0, self.floor)
        self.floor_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        self.floor_entry.config(state="readonly")

        self.room_type_label = tk.Label(self.room_info, text="Room Type:")
        self.room_type_label.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.room_type_entry = tk.Entry(self.room_info, width=15)
        self.room_type_entry.insert(0, ROOM_TYPES[self.room_type]["name"])
        self.room_type_entry.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        self.room_type_entry.config(state="readonly")

        # Booking info section
        self.booking_info = tk.LabelFrame(self.root, text="Booking Information")
        self.booking_info.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
        WinUtils.row_col_configure(self.booking_info, 2, 2)

        self.check_in_date_label = tk.Label(self.booking_info, text="Check-in Date:")
        self.check_in_date_label.grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.check_in_date = DateEntry(self.booking_info, width=15, date_pattern="yyyy-mm-dd")
        self.check_in_date.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        self.check_in_date.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.check_in_date.bind("<Return>", lambda event: self.check_out_date.focus_force())

        self.check_out_date_label = tk.Label(self.booking_info, text="Check-out Date:")
        self.check_out_date_label.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.check_out_date = DateEntry(self.booking_info, width=15, date_pattern="yyyy-mm-dd")
        self.check_out_date.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        self.check_out_date.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.check_out_date.bind("<Return>", lambda event: self.attempt_booking())

        # Buttons
        self.book_button = tk.Button(self.root, text="Book", command=self.attempt_booking)
        self.book_button.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        self.cancel_button = tk.Button(self.root, text="Cancel", command=self.root.destroy)
        self.cancel_button.grid(row=3, column=2, columnspan=2, padx=10, pady=10, sticky="nsew")

        # Will change text to what is wrong with user entered info
        self.exception_label = tk.Label(self.root, text="", fg="red")
        self.exception_label.grid(row=2, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

        self.update_exceptions()

    def update_exceptions(self):
        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()

        check_in_date = self.check_in_date.get_date()
        check_out_date = self.check_out_date.get_date()

        # use regex for email and phone
        if not first_name or not last_name:
            self.exception_label.config(text="A name for the booking is required.")
        # a@a.a
        elif not re.match(r"[^@]+@[^@]+\.[^@.]+", email):
            self.exception_label.config(text="A valid email address is required.")
        # (111)-111-1111
        elif not re.match(r"^\([0-9]{3}\)-[0-9]{3}-[0-9]{4}$", phone):
            self.exception_label.config(text="A valid phone number is required.")
        elif check_in_date >= check_out_date:
            self.exception_label.config(text="Check-out date must be after check-in date.")
        else:
            self.exception_label.config(text="")

    def attempt_booking(self):
        print("book room")

        