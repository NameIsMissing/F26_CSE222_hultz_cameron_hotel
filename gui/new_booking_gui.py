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

        # Personal info section
        self.personal_info = tk.LabelFrame(self.root, text="Personal Information")
        self.personal_info.grid(row=0, column=0, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.personal_info, 2, 4)

        self.first_name_label = tk.Label(self.personal_info, text="First Name:")
        self.first_name_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.first_name_entry = tk.Entry(self.personal_info, width=20)
        self.first_name_entry.grid(row=0, column=1, sticky="w", **WinUtils.PADDING)
        self.first_name_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.first_name_entry.bind("<Return>", lambda event: self.last_name_entry.focus_force())
        self.first_name_entry.focus_force()

        self.last_name_label = tk.Label(self.personal_info, text="Last Name:")
        self.last_name_label.grid(row=0, column=2, sticky="e", **WinUtils.PADDING)
        self.last_name_entry = tk.Entry(self.personal_info, width=20)
        self.last_name_entry.grid(row=0, column=3, sticky="w", **WinUtils.PADDING)
        self.last_name_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.last_name_entry.bind("<Return>", lambda event: self.email_entry.focus_force())

        self.email_label = tk.Label(self.personal_info, text="Email:")
        self.email_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.email_entry = tk.Entry(self.personal_info, width=20)
        self.email_entry.grid(row=1, column=1, sticky="w", **WinUtils.PADDING)
        self.email_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.email_entry.bind("<Return>", lambda event: self.phone_entry.focus_force())

        self.phone_label = tk.Label(self.personal_info, text="Phone Number:")
        self.phone_label.grid(row=1, column=2, sticky="e", **WinUtils.PADDING)
        self.phone_entry = tk.Entry(self.personal_info, width=20)
        self.phone_entry.grid(row=1, column=3, sticky="w", **WinUtils.PADDING)
        self.phone_entry.bind("<FocusOut>", lambda event: self.update_exceptions())
        self.phone_entry.bind("<Return>", lambda event: self.attempt_booking())

        # Stay info section
        self.stay_info = tk.LabelFrame(self.root, text="Room Information")
        self.stay_info.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.stay_info, 4, 2)

        self.floor_label = tk.Label(self.stay_info, text="Floor:")
        self.floor_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.floor_entry = tk.Entry(self.stay_info, width=15)
        self.floor_entry.insert(0, self.floor)
        self.floor_entry.grid(row=0, column=1, sticky="w", **WinUtils.PADDING)
        self.floor_entry.config(state="readonly")

        self.room_type_label = tk.Label(self.stay_info, text="Room Type:")
        self.room_type_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.room_type_entry = tk.Entry(self.stay_info, width=15)
        self.room_type_entry.insert(0, ROOM_TYPES[self.room_type]["name"])
        self.room_type_entry.grid(row=1, column=1, sticky="w", **WinUtils.PADDING)
        self.room_type_entry.config(state="readonly")

        self.check_in_date_label = tk.Label(self.stay_info, text="Check-in Date:")
        self.check_in_date_label.grid(row=2, column=0, sticky="e", **WinUtils.PADDING)
        self.check_in_date = tk.Entry(self.stay_info, width=15)
        self.check_in_date.insert(0, str(self.check_in))
        self.check_in_date.grid(row=2, column=1, sticky="w", **WinUtils.PADDING)
        self.check_in_date.config(state="readonly")


        self.check_out_date_label = tk.Label(self.stay_info, text="Check-out Date:")
        self.check_out_date_label.grid(row=3, column=0, sticky="e", **WinUtils.PADDING)
        self.check_out_date = tk.Entry(self.stay_info, width=15)
        self.check_out_date.insert(0, str(self.check_out))
        self.check_out_date.grid(row=3, column=1, sticky="w", **WinUtils.PADDING)
        self.check_out_date.config(state="readonly")

        # Payment info
        self.payment_info = tk.LabelFrame(self.root, text="Payment Information")
        self.payment_info.grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.payment_info, 2, 2)

        self.nightly_rate_label = tk.Label(self.payment_info, text="Nightly Rate:")
        self.nightly_rate_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.nightly_rate_entry = tk.Entry(self.payment_info, width=15)
        self.nightly_rate_entry.insert(0, f"${ROOM_TYPES[self.room_type]['price']:.2f}")
        self.nightly_rate_entry.grid(row=0, column=1, sticky="w", **WinUtils.PADDING)
        self.nightly_rate_entry.config(state="readonly")

        self.stay_length_label = tk.Label(self.payment_info, text="Stay Length:")
        self.stay_length_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.stay_length_entry = tk.Entry(self.payment_info, width=15)
        self.stay_length_entry.insert(0, f"{self.calculate_stay_length()} night(s)")
        self.stay_length_entry.grid(row=1, column=1, sticky="w", **WinUtils.PADDING)
        self.stay_length_entry.config(state="readonly")

        self.subtotal_label = tk.Label(self.payment_info, text="Subtotal:")
        self.subtotal_label.grid(row=2, column=0, sticky="e", **WinUtils.PADDING)
        self.subtotal_entry = tk.Entry(self.payment_info, width=15)
        subtotal = ROOM_TYPES[self.room_type]["price"] * self.calculate_stay_length()
        self.subtotal_entry.insert(0, f"${subtotal:.2f}")
        self.subtotal_entry.grid(row=2, column=1, sticky="w", **WinUtils.PADDING)
        self.subtotal_entry.config(state="readonly")

        self.sales_tax_label = tk.Label(self.payment_info, text="Sales Tax (6.625%):")
        self.sales_tax_label.grid(row=3, column=0, sticky="e", **WinUtils.PADDING)
        self.sales_tax_entry = tk.Entry(self.payment_info, width=15)
        sales_tax = subtotal * 0.06625
        self.sales_tax_entry.insert(0, f"${sales_tax:.2f}")
        self.sales_tax_entry.grid(row=3, column=1, sticky="w", **WinUtils.PADDING)
        self.sales_tax_entry.config(state="readonly")

        self.stay_info_total_label = tk.Label(self.payment_info, text="Total:")
        self.stay_info_total_label.grid(row=4, column=0, sticky="e", **WinUtils.PADDING)
        self.stay_info_total_entry = tk.Entry(self.payment_info, width=15)
        total = subtotal + sales_tax
        self.stay_info_total_entry.insert(0, f"${total:.2f}")
        self.stay_info_total_entry.grid(row=4, column=1, sticky="w", **WinUtils.PADDING)
        self.stay_info_total_entry.config(state="readonly")


        ### BOTTOM PANEL ###

        # Will change text to what is wrong with user entered info
        self.exception_label = tk.Label(self.root, text="", fg="red")
        self.exception_label.grid(row=2, column=0, columnspan=2, sticky="nsew")

        self.book_button = tk.Button(self.root, text="Book", command=self.attempt_booking)
        self.book_button.grid(row=3, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.cancel_button = tk.Button(self.root, text="Cancel", command=self.root.destroy)
        self.cancel_button.grid(row=3, column=1, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

        self.update_exceptions()

    def update_exceptions(self):
        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()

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

        customer_info = {
            "name": f"{self.first_name_entry.get()} {self.last_name_entry.get()}",
            "email": self.email_entry.get(),
            "phone_number": self.phone_entry.get()
        }

        if Reservation.is_room_available(floor, room_type, check_in, check_out):
            reservation = Reservation(customer_info, floor, room_type, check_in, check_out)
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

        