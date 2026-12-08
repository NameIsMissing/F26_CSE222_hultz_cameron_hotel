import tkinter as tk
from tkinter import messagebox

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
        self.personal_info = tk.LabelFrame(self.root, text="Personal Information", bg=WinUtils.BG_COLOR, fg="white")
        self.personal_info.grid(row=0, column=0, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.personal_info, 2, 4)

        personal_info = [
            ("First Name:", reservation.name.split(" ")[0]),
            ("Last Name:", reservation.name.split(" ")[-1]),
            ("Email:", reservation.email),
            ("Phone Number:", reservation.phone_number)
        ]

        for i, info in enumerate(personal_info):
            label_text = info[0]
            entry_value = info[1]

            label = tk.Label(self.personal_info, text=label_text, **WinUtils.LABEL_CONFIG)
            label.grid(row=(i // 2), column=(i % 2) * 2, sticky="e", **WinUtils.PADDING)

            entry = tk.Entry(self.personal_info, width=20)
            entry.grid(row=(i // 2), column=(i % 2) * 2 + 1, sticky="w", **WinUtils.PADDING)
            entry.insert(0, entry_value)
            entry.config(state="readonly")

        # Stay info section
        self.stay_info = tk.LabelFrame(self.root, text="Room Information", bg=WinUtils.BG_COLOR, fg="white")
        self.stay_info.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.stay_info, 5, 2)

        stay_info = [
            ("Floor:", reservation.floor),
            ("Room Type:", ROOM_TYPES[reservation.type]["name"]),
            ("Room Number:", reservation.room.number),
            ("Check-in Date:", str(reservation.check_in_date)),
            ("Check-out Date:", str(reservation.check_out_date))
        ]

        for i, info in enumerate(stay_info):
            label_text = info[0]
            entry_value = info[1]


            label = tk.Label(self.stay_info, text=label_text, **WinUtils.LABEL_CONFIG)
            label.grid(row=i, column=0, sticky="e", **WinUtils.PADDING)

            entry = tk.Entry(self.stay_info, width=15)
            entry.grid(row=i, column=1, sticky="w", **WinUtils.PADDING)
            entry.insert(0, entry_value)
            entry.config(state="readonly")

        # Payment info
        self.payment_info = tk.LabelFrame(self.root, text="Payment Information", bg=WinUtils.BG_COLOR, fg="white")
        self.payment_info.grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.payment_info, 5, 2)

        stay_length = BookingInfo.calculate_stay_length(reservation)

        payment_info = [
            ("Nightly Rate:", f"${ROOM_TYPES[reservation.type]['price']:.2f}"),
            ("Stay Length:", f"{stay_length} night(s)"),
            ("Subtotal:", f"${ROOM_TYPES[reservation.type]['price'] * stay_length:.2f}"),
            ("Sales Tax (6.625%):", f"${ROOM_TYPES[reservation.type]['price'] * stay_length * 0.06625:.2f}"),
            ("Total:", f"${(ROOM_TYPES[reservation.type]['price'] * stay_length) * 1.06625:.2f}")
        ]

        for i, info in enumerate(payment_info):
            label_text = info[0]
            entry_value = info[1]

            label = tk.Label(self.payment_info, text=label_text, **WinUtils.LABEL_CONFIG)
            label.grid(row=i, column=0, sticky="e", **WinUtils.PADDING)

            entry = tk.Entry(self.payment_info, width=15)
            entry.grid(row=i, column=1, sticky="w", **WinUtils.PADDING)
            entry.insert(0, entry_value)
            entry.config(state="readonly")
        
        self.cancel_button = tk.Button(self.root, text="Cancel Booking", command=self.cancel_booking, **WinUtils.BUTTON_CONFIG)
        self.cancel_button.grid(row=2, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.exit_button = tk.Button(self.root, text="Exit", command=self.root.destroy, **WinUtils.BUTTON_CONFIG)
        self.exit_button.config(bg="#E91D19", activebackground="#DF483A")  # Exit button red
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
