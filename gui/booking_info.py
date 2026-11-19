import tkinter as tk
from tkinter import messagebox
from datetime import date

from application.reservation import Reservation

from data.reservation_data import ReservationData
import gui.window_utilities as WinUtils

ROOM_TYPES = {
    "KR": {"name": "King Room", "price": 59},
    "TR": {"name": "Twin Room", "price": 69},
    "DR": {"name": "Deluxe King Room", "price": 75},
    "CR": {"name": "Corner King Room", "price": 90},
    "CS": {"name": "Corner Suite", "price": 110}
}

class BookingInfo:
    def __init__(self, reservation: Reservation):
        self.reservation = reservation

        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "New Booking", 600, 400)
        WinUtils.row_col_configure(self.root, 3, 2)
        scale = self.root.winfo_screenheight() / 1080

        # Personal info section
        self.personal_info = tk.LabelFrame(self.root, text="Personal Information")
        self.personal_info.grid(row=0, column=0, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.personal_info, 2, 4)

        self.first_name_label = tk.Label(self.personal_info, text="First Name:")
        self.first_name_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.first_name_entry = tk.Entry(self.personal_info, width=20)
        self.first_name_entry.grid(row=0, column=1, sticky="w", **WinUtils.PADDING)
        # First name is considered everything before the first space.
        self.first_name_entry.insert(0, reservation.name.split(" ")[0])
        self.first_name_entry.config(state="readonly")

        self.last_name_label = tk.Label(self.personal_info, text="Last Name:")
        self.last_name_label.grid(row=0, column=2, sticky="e", **WinUtils.PADDING)
        self.last_name_entry = tk.Entry(self.personal_info, width=20)
        self.last_name_entry.grid(row=0, column=3, sticky="w", **WinUtils.PADDING)
        # Last name is considered everything after the first space.
        self.last_name_entry.insert(0, reservation.name.split(" ")[-1])
        self.last_name_entry.config(state="readonly")

        self.email_label = tk.Label(self.personal_info, text="Email:")
        self.email_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.email_entry = tk.Entry(self.personal_info, width=20)
        self.email_entry.grid(row=1, column=1, sticky="w", **WinUtils.PADDING)
        self.email_entry.insert(0, reservation.email)
        self.email_entry.config(state="readonly")

        self.phone_label = tk.Label(self.personal_info, text="Phone Number:")
        self.phone_label.grid(row=1, column=2, sticky="e", **WinUtils.PADDING)
        self.phone_entry = tk.Entry(self.personal_info, width=20)
        self.phone_entry.grid(row=1, column=3, sticky="w", **WinUtils.PADDING)
        self.phone_entry.insert(0, reservation.phone_number)
        self.phone_entry.config(state="readonly")

        # Stay info section
        self.stay_info = tk.LabelFrame(self.root, text="Room Information")
        self.stay_info.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.stay_info, 4, 2)

        self.floor_label = tk.Label(self.stay_info, text="Floor:")
        self.floor_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.floor_entry = tk.Entry(self.stay_info, width=15)
        self.floor_entry.grid(row=0, column=1, sticky="w", **WinUtils.PADDING)
        self.floor_entry.insert(0, reservation.floor)
        self.floor_entry.config(state="readonly")

        self.room_type_label = tk.Label(self.stay_info, text="Room Type:")
        self.room_type_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.room_type_entry = tk.Entry(self.stay_info, width=15)
        self.room_type_entry.insert(0, reservation.type)
        self.room_type_entry.grid(row=1, column=1, sticky="w", **WinUtils.PADDING)
        self.room_type_entry.config(state="readonly")

        self.check_in_date_label = tk.Label(self.stay_info, text="Check-in Date:")
        self.check_in_date_label.grid(row=2, column=0, sticky="e", **WinUtils.PADDING)
        self.check_in_date = tk.Entry(self.stay_info, width=15)
        self.check_in_date.insert(0, str(reservation.check_in_date))
        self.check_in_date.grid(row=2, column=1, sticky="w", **WinUtils.PADDING)
        self.check_in_date.config(state="readonly")


        self.check_out_date_label = tk.Label(self.stay_info, text="Check-out Date:")
        self.check_out_date_label.grid(row=3, column=0, sticky="e", **WinUtils.PADDING)
        self.check_out_date = tk.Entry(self.stay_info, width=15)
        self.check_out_date.insert(0, str(reservation.check_out_date))
        self.check_out_date.grid(row=3, column=1, sticky="w", **WinUtils.PADDING)
        self.check_out_date.config(state="readonly")

        # Payment info
        self.payment_info = tk.LabelFrame(self.root, text="Payment Information")
        self.payment_info.grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.payment_info, 2, 2)

        self.nightly_rate_label = tk.Label(self.payment_info, text="Nightly Rate:")
        self.nightly_rate_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.nightly_rate_entry = tk.Entry(self.payment_info, width=15)
        self.nightly_rate_entry.insert(0, f"${ROOM_TYPES[reservation.type]['price']:.2f}")
        self.nightly_rate_entry.grid(row=0, column=1, sticky="w", **WinUtils.PADDING)
        self.nightly_rate_entry.config(state="readonly")

        self.stay_length_label = tk.Label(self.payment_info, text="Stay Length:")
        self.stay_length_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.stay_length_entry = tk.Entry(self.payment_info, width=15)
        self.stay_length_entry.insert(0, f"{BookingInfo.calculate_stay_length(reservation)} night(s)")
        self.stay_length_entry.grid(row=1, column=1, sticky="w", **WinUtils.PADDING)
        self.stay_length_entry.config(state="readonly")

        self.subtotal_label = tk.Label(self.payment_info, text="Subtotal:")
        self.subtotal_label.grid(row=2, column=0, sticky="e", **WinUtils.PADDING)
        self.subtotal_entry = tk.Entry(self.payment_info, width=15)
        subtotal = ROOM_TYPES[reservation.type]["price"] * BookingInfo.calculate_stay_length(reservation)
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

        self.cancel_button = tk.Button(self.root, text="Cancel Booking", command=self.cancel_booking)
        self.cancel_button.grid(row=2, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.exit_button = tk.Button(self.root, text="Exit", command=self.root.destroy)
        self.exit_button.grid(row=2, column=1, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

    def cancel_booking(self):
        if not messagebox.askyesno("Confirm", "Are you sure you want to cancel this booking?", parent=self.root):
            return

        self.reservation.room.cancel_booking(self.reservation.check_in_date, self.reservation.check_out_date)
        ReservationData.resevations().remove(self.reservation)

        messagebox.showinfo("Booking Cancelled", "The booking has been successfully cancelled.", parent=self.root)

        self.root.destroy()

    @staticmethod
    def calculate_stay_length(reservation: Reservation) -> int:
        check_in_date = reservation.check_in_date
        check_out_date = reservation.check_out_date

        if check_out_date <= check_in_date:
            return 0

        stay_length = (check_out_date - check_in_date).days
        return stay_length
