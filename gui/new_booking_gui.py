import re
import tkinter as tk
from datetime import date
from tkinter import messagebox

from application.reservation import Reservation
import gui.window_utilities as WinUtils

ROOM_TYPES = {
    "KR": {"name": "King Room", "price": 59},
    "TR": {"name": "Twin Room", "price": 69},
    "DR": {"name": "Deluxe King Room", "price": 75},
    "CR": {"name": "Corner King Room", "price": 90},
    "CS": {"name": "Corner Suite", "price": 110}
}

class NewBookingGUI:
    def __init__(self, type: str, floor: str, check_in: date, check_out: date):
        self.room_type = type
        self.floor = floor
        self.check_in = check_in
        self.check_out = check_out

        if self.room_type not in ROOM_TYPES:
            raise ValueError(f"Invalid room type: {self.room_type}")

        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "New Booking", 600, 400)
        WinUtils.row_col_configure(self.root, 4, 2)
        scale = self.root.winfo_screenheight() / 1080

        ### PERSONAL INFO SECTION ###
        self.personal_info = tk.LabelFrame(self.root, text="Personal Information", bg=WinUtils.BG_COLOR, fg="white")
        self.personal_info.grid(row=0, column=0, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.personal_info, 2, 4)

        self.personal_info_entries = {}

        labels = [
            ("First Name:", lambda _: self.personal_info_entries["Last Name:"].focus_force()),
            ("Last Name:", lambda _: self.personal_info_entries["Email:"].focus_force()),
            ("Email:", lambda _: self.personal_info_entries["Phone Number:"].focus_force()),
            ("Phone Number:", lambda _: self.attempt_booking())
        ]

        for i, label in enumerate(labels):
            text, command = label

            label = tk.Label(self.personal_info, text=text, **WinUtils.LABEL_CONFIG)
            label.grid(row=(i // 2), column=(i % 2) * 2, sticky="e", **WinUtils.PADDING)

            entry = tk.Entry(self.personal_info)
            entry.grid(row=(i // 2), column=(i % 2) * 2 + 1, sticky="w", **WinUtils.PADDING)

            entry.bind("<FocusOut>", lambda _: self.update_exceptions())
            entry.bind("<Return>", command)

            self.personal_info_entries[text] = entry

        self.personal_info_entries["First Name:"].focus_force()

        ### STAY INFO SECTION ###
        self.stay_info = tk.LabelFrame(self.root, text="Room Information", bg=WinUtils.BG_COLOR, fg="white")
        self.stay_info.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.stay_info, 5, 2)

        stay_info = [
            ("Floor:", self.floor),
            ("Room Type:", ROOM_TYPES[self.room_type]["name"]),
            ("Room Number:", "To be assigned"),
            ("Check-in Date:", str(self.check_in)),
            ("Check-out Date:", str(self.check_out))
        ]

        for i, info in enumerate(stay_info):
            text, value = info

            label = tk.Label(self.stay_info, text=text, **WinUtils.LABEL_CONFIG)
            label.grid(row=i, column=0, sticky="e", **WinUtils.PADDING)

            entry = tk.Entry(self.stay_info, width=15)
            entry.grid(row=i, column=1, sticky="w", **WinUtils.PADDING)
            entry.insert(0, value)
            entry.config(state="readonly")

        ### PAYMENT INFO SECTION ###
        self.payment_info = tk.LabelFrame(self.root, text="Payment Information", bg=WinUtils.BG_COLOR, fg="white")
        self.payment_info.grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.payment_info, 5, 2)

        stay_length = self.calculate_stay_length()

        payment_info = [
            ("Nightly Rate:", f"${ROOM_TYPES[self.room_type]['price']:.2f}"),
            ("Stay Length:", f"{stay_length} night(s)"),
            ("Subtotal:", f"${ROOM_TYPES[self.room_type]['price'] * stay_length:.2f}"),
            ("Sales Tax (6.625%):", f"${ROOM_TYPES[self.room_type]['price'] * stay_length * 0.06625:.2f}"),
            ("Total:", f"${(ROOM_TYPES[self.room_type]['price'] * stay_length) * 1.06625:.2f}")
        ]

        for i, info in enumerate(payment_info):
            text, value = info

            label = tk.Label(self.payment_info, text=text, **WinUtils.LABEL_CONFIG)
            label.grid(row=i, column=0, sticky="e", **WinUtils.PADDING)

            entry = tk.Entry(self.payment_info, width=15)
            entry.grid(row=i, column=1, sticky="w", **WinUtils.PADDING)
            entry.insert(0, value)
            entry.config(state="readonly")

        ### BOTTOM PANEL ###

        # Will change text to what is wrong with user entered info
        self.exception_label = tk.Label(self.root, text="", **WinUtils.LABEL_CONFIG)
        self.exception_label.config(fg="red")
        self.exception_label.grid(row=2, column=0, columnspan=2, sticky="nsew")

        self.book_button = tk.Button(self.root, text="Book", command=self.attempt_booking, **WinUtils.BUTTON_CONFIG)
        self.book_button.grid(row=3, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.cancel_button = tk.Button(self.root, text="Cancel", command=self.root.destroy, **WinUtils.BUTTON_CONFIG)
        self.cancel_button.config(bg="#E91D19", activebackground="#DF483A")  # Exit button red
        self.cancel_button.grid(row=3, column=1, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

        self.update_exceptions()

    def update_exceptions(self):
        first_name = self.personal_info_entries['First Name:'].get()
        last_name = self.personal_info_entries['Last Name:'].get()
        email = self.personal_info_entries['Email:'].get()
        phone = self.personal_info_entries['Phone Number:'].get()

        # use regex for email and phone
        if not first_name or not last_name:
            self.exception_label.config(text="A name for the booking is required.")
        # a@a.a
        elif not re.match(r"[^@]+@[^@.]+\.[^@.]+", email):
            self.exception_label.config(text="A valid email address is required.")
        # (111)-111-1111
        elif not re.match(r"^\([0-9]{3}\)-[0-9]{3}-[0-9]{4}$", phone):
            self.exception_label.config(text="A valid phone number is required. Use this format: (111)-111-1111.")
        else:
            self.exception_label.config(text="")

    def attempt_booking(self):
        self.update_exceptions()

        if self.exception_label.cget("text") != "":
            messagebox.showerror("Error", self.exception_label.cget("text"), parent=self.root)
            return

        room_type = self.room_type
        floor = self.floor
        check_in = self.check_in
        check_out = self.check_out

        first_name = self.personal_info_entries['First Name:'].get()
        last_name = self.personal_info_entries['Last Name:'].get()
        email = self.personal_info_entries['Email:'].get()
        phone = self.personal_info_entries['Phone Number:'].get()

        customer_info = {
            "name": f"{first_name} {last_name}",
            "email": email,
            "phone_number": phone
        }

        if Reservation.is_room_available(floor, room_type, check_in, check_out):
            Reservation(customer_info, floor, room_type, check_in, check_out)
            messagebox.showinfo("Success",
                f"Booking successful for {customer_info['name']} in " + \
                f"a {ROOM_TYPES[room_type]['name']} on {floor}.",
                parent=self.root
            )
            self.root.destroy()
        else:
            messagebox.showerror("Error",
                f"No available {ROOM_TYPES[room_type]['name']}s " + \
                f"on {floor} for the selected dates.",
                parent=self.root
            )

    def calculate_stay_length(self):
        check_in_date = self.check_in
        check_out_date = self.check_out
        
        if check_out_date <= check_in_date:
            return 0

        stay_length = (check_out_date - check_in_date).days
        return stay_length

        