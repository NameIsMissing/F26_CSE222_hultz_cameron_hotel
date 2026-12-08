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

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",
                        background=WinUtils.BG_COLOR,
                        foreground="white",
                        fieldbackground=WinUtils.BG_COLOR,
                        font=("Arial", 10),
                        relief="flat")
        style.configure("Treeview.Heading",
                        background=WinUtils.BG_COLOR,
                        foreground="white",
                        font=("Arial", 10))
        style.map("Treeview.Heading",
                  background=[("active", WinUtils.BG_COLOR_LIGHT),
                              ("pressed", WinUtils.BG_COLOR_LIGHT)])

        self.reservation_list = ttk.Treeview(self.root, columns=("name", "floor", "type", "room_number", "in_date", "out_date"), show="headings")
        self._sort_reverse = {}
        self.reservation_list.heading("name", text="Name", command=lambda: self.sort_reservations("name"))
        self.reservation_list.heading("floor", text="Floor", command=lambda: self.sort_reservations("floor"))
        self.reservation_list.heading("type", text="Type", command=lambda: self.sort_reservations("type"))
        self.reservation_list.heading("room_number", text="Number", command=lambda: self.sort_reservations("room_number"))
        self.reservation_list.heading("in_date", text="Check-In", command=lambda: self.sort_reservations("in_date"))
        self.reservation_list.heading("out_date", text="Check-Out", command=lambda: self.sort_reservations("out_date"))

        self.reservation_list.column("name", width=int(230 * scale))
        self.reservation_list.column("floor", width=int(60 * scale))
        self.reservation_list.column("type", width=int(50 * scale))
        self.reservation_list.column("room_number", width=int(70 * scale))
        self.reservation_list.column("in_date", width=int(90 * scale))
        self.reservation_list.column("out_date", width=int(90 * scale))

        self.reservation_list.grid(row=0, column=0, columnspan=3, **WinUtils.WIDGET_DEFAULTS)

        self.populate_reservations()

        self.view_details_button = tk.Button(self.root, text="View Details", command=self.view_details, **WinUtils.BUTTON_CONFIG)
        self.view_details_button.grid(row=1, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.cancel_button = tk.Button(self.root, text="Cancel Booking", command=self.cancel_booking, **WinUtils.BUTTON_CONFIG)
        self.cancel_button.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)

        self.exit_button = tk.Button(self.root, text="Exit", command=self.root.destroy, **WinUtils.BUTTON_CONFIG)
        self.exit_button.config(bg="#E91D19", activebackground="#DF483A")  # Exit button red
        self.exit_button.grid(row=1, column=2, ipadx=25, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

    def populate_reservations(self):
        self.reservation_list.delete(*self.reservation_list.get_children())

        reservations = sorted(
            ReservationData.resevations(),
            key=lambda reservation: (reservation.room.number, reservation.type)
        )

        for reservation in reservations:
            self.reservation_list.insert("", tk.END, values=(
                reservation.name,
                reservation.floor,
                reservation.type,
                reservation.room.number,
                reservation.check_in_date.strftime("%Y-%m-%d"),
                reservation.check_out_date.strftime("%Y-%m-%d")
            ))

    def sort_reservations(self, column: str):
        reverse = self._sort_reverse.get(column, False)
        items = list(self.reservation_list.get_children(""))

        def sort_key(item: str):
            value = self.reservation_list.set(item, column)
            if column == "room_number":
                return int(value)
            if column in ("in_date", "out_date"):
                return date.fromisoformat(value)
            return value.casefold()

        items.sort(key=sort_key, reverse=reverse)
        for index, item in enumerate(items):
            self.reservation_list.move(item, "", index)

        self._sort_reverse[column] = not reverse

    def disable_buttons(self):
        self.view_details_button.config(state="disabled")
        self.cancel_button.config(state="disabled")
        self.exit_button.config(state="disabled")

    def enable_buttons(self):
        self.view_details_button.config(state="normal")
        self.cancel_button.config(state="normal")
        self.exit_button.config(state="normal")

    def get_selected_reservations(self) -> list[Reservation] | None:
        selected_items = self.reservation_list.selection()
        if not selected_items:
            messagebox.showerror("Error", "Please select a booking.", parent=self.root)
            return None

        selected_reservations = []

        for selected_item in selected_items:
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

                    selected_reservations.append(reservation)
                    break

        if len(selected_reservations) > 0:
            return selected_reservations
        else:
            messagebox.showerror("Error", "Selected booking(s) not found.", parent=self.root)
            return None

    def view_details(self):
        reservations = self.get_selected_reservations()

        if reservations is None:
            return

        if len(reservations) == 1:
            self.disable_buttons()
            info = BookingInfo(reservations[0])
            info.root.wait_window()
            self.populate_reservations()
            self.enable_buttons()
        else:
            messagebox.showerror("Error", "Please only select one booking at a time.", parent=self.root)

    def cancel_booking(self):
        # Selection Validation
        reservations = self.get_selected_reservations()
        reservation_list = ReservationData.resevations()

        if not reservations:
            return
        
        if not messagebox.askyesno("Confirm", f"You are about to cancel {len(reservations)} booking(s). Are you sure?", parent=self.root):
            return


        for reservation in reservations:
            reservation.room.cancel_booking(reservation.check_in_date, reservation.check_out_date)
            reservation_list.remove(reservation)
            self.reservation_list.delete(self.reservation_list.selection()[0])

        messagebox.showinfo("Success", "Booking(s) cancelled successfully.", parent=self.root)