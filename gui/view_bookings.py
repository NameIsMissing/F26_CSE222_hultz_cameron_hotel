import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import date

from gui.booking_info import BookingInfo
import gui.window_utilities as WinUtils
from application.reservation import Reservation

from data.reservation_data import ReservationData

# Should show a list of all the bookings a user has made with their account.
# Select booking from list
#          V
# View Details, Edit, Cancel

class ViewBookingsGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "View Bookings", 600, 400)
        WinUtils.row_col_configure(self.root, 2, 3)
        scale = self.root.winfo_screenheight() / 1080



        self.reservation_list = ttk.Treeview(self.root, columns=("name", "floor", "type", "room_number", "in_date", "out_date"), show="headings")
        self.reservation_list.heading("name", text="Name")
        self.reservation_list.heading("floor", text="Floor")
        self.reservation_list.heading("type", text="Type")
        self.reservation_list.heading("room_number", text="Number")
        self.reservation_list.heading("in_date", text="Check-In")
        self.reservation_list.heading("out_date", text="Check-Out")

        self.reservation_list.column("name", width=int(190 * scale))
        self.reservation_list.column("floor", width=int(100 * scale))
        self.reservation_list.column("type", width=int(50 * scale))
        self.reservation_list.column("room_number", width=int(70 * scale))
        self.reservation_list.column("in_date", width=int(90 * scale))
        self.reservation_list.column("out_date", width=int(90 * scale))

        self.reservation_list.grid(row=0, column=0, columnspan=3, **WinUtils.WIDGET_DEFAULTS)

        self.populate_reservations()

        self.view_details_button = ttk.Button(self.root, text="View Details", command=self.view_details)
        self.view_details_button.grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.cancel_button = ttk.Button(self.root, text="Cancel Booking", command=self.cancel_booking)
        self.cancel_button.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)

        self.exit_button = ttk.Button(self.root, text="Exit", command=self.root.destroy)
        self.exit_button.grid(row=1, column=2, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

    def populate_reservations(self):
        self.reservation_list.delete(*self.reservation_list.get_children())

        for reservation in ReservationData.resevations():
            self.reservation_list.insert("", tk.END, values=(
                reservation.name,
                reservation.floor,
                reservation.type,
                reservation.room.number,
                reservation.check_in_date.strftime("%Y-%m-%d"),
                reservation.check_out_date.strftime("%Y-%m-%d")
            ))

    def disable_buttons(self):
        self.view_details_button.config(state="disabled")
        self.cancel_button.config(state="disabled")
        self.exit_button.config(state="disabled")

    def enable_buttons(self):
        self.view_details_button.config(state="enabled")
        self.cancel_button.config(state="enabled")
        self.exit_button.config(state="enabled")

    def get_selected_reservation(self) -> Reservation | None:
        selected_items = self.reservation_list.selection()
        if not selected_items:
            messagebox.showerror("Error", "Please select a booking.", parent=self.root)
            return None
        elif len(selected_items) > 1:
            messagebox.showerror("Error", "Please select only one booking at a time.", parent=self.root)
            return None

        selected_item = next(iter(selected_items))
        reservation_values = self.reservation_list.item(selected_item, 'values')
        name, floor, type, number, check_in_str, check_out_str = reservation_values
        check_in_date = date.fromisoformat(check_in_str)
        check_out_date = date.fromisoformat(check_out_str)

        

        # Find the reservation object
        for reservation in ReservationData.resevations():
            if (reservation.name == name and reservation.floor == floor and
                reservation.type == type and reservation.room.number == int(number) and
                reservation.check_in_date == check_in_date and
                reservation.check_out_date == check_out_date):

                return reservation

        messagebox.showerror("Error", "Selected booking not found.", parent=self.root)
        return None

    def view_details(self):
        reservation = self.get_selected_reservation()

        if reservation:
            self.disable_buttons()
            info = BookingInfo(reservation)
            info.root.wait_window()
            self.populate_reservations()
            self.enable_buttons()

    def cancel_booking(self):
        # Selection Validation
        reservation = self.get_selected_reservation()
        reservations = ReservationData.resevations()

        if not reservation:
            return
        
        if not messagebox.askyesno("Confirm", "Are you sure you want to cancel this booking?", parent=self.root):
            return

        reservation.room.cancel_booking(reservation.check_in_date, reservation.check_out_date)
        reservations.remove(reservation)
        self.reservation_list.delete(self.reservation_list.selection()[0])

        messagebox.showinfo("Success", "Booking cancelled successfully.", parent=self.root)