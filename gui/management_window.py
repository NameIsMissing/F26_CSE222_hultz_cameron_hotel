import datetime
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
from PIL import Image, ImageTk

from application.reservation import Reservation
import gui.window_utilities as WinUtils
from application.account import Account

from gui.new_booking_gui import NewBookingGUI
from gui.view_bookings import ViewBookingsGUI

from data.hotel_data import HotelData
from data.reservation_data import ReservationData
from data.account_data import AccountData

### TODO: show why room is disabled, say ROOM TYPE is sold out for floor X
#   TODO: Save changes to file when a change is made, (call save function after wait_window())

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
        WinUtils.row_col_configure(self.root, 6, 3)
        self.root.protocol("WM_DELETE_WINDOW", self.exit)
        scale = self.root.winfo_screenheight() / 1080

        label_text = ""
        if self.account.first_login:
            label_text = "Welcome to Rest-A-While Hotel!"
        else:
            label_text = "Welcome back, " + self.account.username + "!"

        tk.Label(self.root, text=label_text, font=("Helvetica", 12)).grid(
            row=0, column=0, sticky="w", **WinUtils.PADDING
        )

        self.sign_out_button = ttk.Button(self.root, text="Sign Out", width=10, command=self.sign_out)
        self.sign_out_button.grid(row=0, column=0, sticky="nes", **WinUtils.PADDING)

        self.hotel_status_button = ttk.Button(self.root, text="Hotel Status")
        self.hotel_status_button.grid(row=0, column=1, columnspan=2, **WinUtils.WIDGET_DEFAULTS)

        try:
            photo = Image.open("assets/hotel.png")
        except FileNotFoundError as e:
            messagebox.showerror("Error", "Failed to load hotel image.")
            photo = None

        if photo is not None:
            photo = photo.resize((int(360 * scale), int(315 * scale)))
            photo = ImageTk.PhotoImage(photo)
            self.hotel_photoimage = tk.Label(self.root, image=photo)
            self.hotel_photoimage.grid(row=1, column=0, rowspan=4, **WinUtils.WIDGET_DEFAULTS)
            self.hotel_image = photo


        self.selected_floor = tk.StringVar(value="Select Floor")

        self.floor_selector = tk.OptionMenu(
            self.root,
            self.selected_floor,
            "Ground Floor",
            "Floor 2",
            "Floor 3",
            command=self.floor_change
        )
        self.floor_selector.grid(row=1, column=1, columnspan=2, sticky="new", **WinUtils.PADDING)

        # Room Type Selection 
        self.room_type_frame = tk.LabelFrame(self.root, text="Room Type")
        self.room_type_frame.grid(row=2, column=1, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.room_type_frame, 5, 1)

        self.selected_room_type = tk.StringVar(value="Room Type")


        rb_defaults = {"variable": self.selected_room_type,
                          "state": "disabled",
                          "command": lambda: [self.update_exceptions(), self.room_change(), self.update_room_availability()]}

        button_options = [
            {"text": "Twin Room", "value": "TR", **rb_defaults},
            {"text": "King Room", "value": "KR", **rb_defaults},
            {"text": "Deluxe King Room", "value": "DR", **rb_defaults},
            {"text": "Corner King Room", "value": "CR", **rb_defaults},
            {"text": "Corner Suite", "value": "CS", **rb_defaults}
        ]

        self.radio_buttons = []

        for options in button_options:
            rb = tk.Radiobutton(self.room_type_frame, **options)
            rb.grid(row=button_options.index(options), column=0, sticky="w")
            self.radio_buttons.append(rb)
        
        # Check in and Check out date
        self.dates_frame = tk.LabelFrame(self.root, text="Stay Dates")
        self.dates_frame.grid(row=3, column=1, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        WinUtils.row_col_configure(self.dates_frame, 4, 2)

        self.check_in_label = tk.Label(self.dates_frame, text="Check-In:")
        self.check_in_label.grid(row=0, column=0, sticky="e", **WinUtils.PADDING)
        self.check_in_date = DateEntry(
            self.dates_frame,
            width=12,
            background="darkblue",
            foreground="white",
            borderwidth=2,
            mindate=datetime.date.today(),
            date_pattern="yyyy-mm-dd"
        )

        self.check_in_date.grid(row=0, column=1)

        self.check_in_date.bind("<<DateEntrySelected>>", lambda event:
                                [self.update_room_availability(),
                                 self.update_exceptions(),
                                 self.update_date_selector()])


        self.check_out_label = tk.Label(self.dates_frame, text="Check-Out:")
        self.check_out_label.grid(row=1, column=0, sticky="e", **WinUtils.PADDING)
        self.check_out_date = DateEntry(
            self.dates_frame,
            width=12,
            background="darkblue",
            foreground="white",
            borderwidth=2,
            mindate=datetime.date.today() + datetime.timedelta(days=1),
            date_pattern="yyyy-mm-dd"
        )

        self.check_out_date.set_date(datetime.date.today() + datetime.timedelta(days=1))
        self.check_out_date.grid(row=1, column=1)

        self.check_out_date.bind("<<DateEntrySelected>>", lambda event:
                                 [self.update_room_availability(),
                                  self.update_exceptions()])


        self.exception_label = tk.Label(self.root, text="did stuff wrong", fg="red")
        self.exception_label.grid(row=5, column=0, sticky="nsew")

        self.book_button = ttk.Button(self.root, text="Book New Room", command=self.new_booking, state="disabled")
        self.book_button.grid(row=4, column=1, columnspan=2, **WinUtils.WIDGET_DEFAULTS)

        self.view_bookings_button = ttk.Button(self.root, text="View Existing Bookings", command=self.view_bookings)
        self.view_bookings_button.grid(row=5, column=1, columnspan=2, **WinUtils.WIDGET_DEFAULTS)

        WinUtils.center_window(self.root)

        self.update_exceptions()

        if self.account.first_login:
            result = messagebox.askyesno("Welcome!", "Welcome to Rest-A-While Hotel! Do you want to go on a welcome tour?")

            if result:
                print("Tour")

    def update_exceptions(self):
        room_type = self.selected_room_type.get()
        floor = self.selected_floor.get()
        check_in = self.check_in_date.get_date()
        check_out = self.check_out_date.get_date()

        if floor == "Select Floor":
            self.exception_label.config(text="Please select a floor.")
        elif room_type == "Room Type":
            self.exception_label.config(text="Please select a room type.")
        elif check_in >= check_out:
            self.exception_label.config(text="Check-out date must be after check-in date.")
        elif check_in < datetime.date.today():
            self.exception_label.config(text="Check-in date cannot be in the past.")
        elif not Reservation.is_room_available(floor, room_type, check_in, check_out):
            self.exception_label.config(text="The selected room is not available for the chosen dates.")
        else:
            self.exception_label.config(text="")

        if self.exception_label.cget("text"):
            self.book_button.config(state="disabled")
        else:
            self.book_button.config(state="normal")

    def update_date_selector(self):
        min_date = self.check_in_date.get_date() + datetime.timedelta(days=1)

        self.update_exceptions()
        self.check_out_date.config(mindate=min_date)

        if self.check_out_date.get_date() < min_date:
            self.check_out_date.set_date(min_date)

        self.update_room_availability()

    def update_room_availability(self):
        floor = self.selected_floor.get()
        check_in = self.check_in_date.get_date()
        check_out = self.check_out_date.get_date()

        if floor == "Select Floor":
            self.disable_room_type("ALL")
            return

        room_types = HotelData.hotel()[floor]

        if room_types is None:
            return

        self.disable_room_type("ALL")

        for rooms in room_types:
            for room in room_types[rooms]:
                if room.is_room_available(check_in, check_out):
                    self.enable_room_type([room.type])
                    break

        self.update_exceptions()
            
    def floor_change(self, floor):
        self.selected_floor.set(floor)
        self.update_room_availability()

        sold_out_types = []
        for button in self.radio_buttons:
            if button.cget("state") == "disabled":
                sold_out_types.append(button.cget("text"))

        if sold_out_types:
            if len(sold_out_types) == 5:
                messagebox.showinfo("Sold Out", "All room types are sold out for the selected floor and dates.")
            else:
                messagebox.showinfo("Sold Out", "The following room types are sold out for the selected floor and dates: " + ", ".join(sold_out_types))
        
    def room_change(self):
        self.book_button.config(state="normal")
        self.update_room_availability()
        self.update_exceptions()

    # Takes in a list of room types to be enabled/disabled or ALL
    def enable_room_type(self, room_type: list[str] | str):
        for button in self.radio_buttons:
            if room_type == "ALL" or button.cget("text") in room_type:
                button.config(state="normal")

    def disable_room_type(self, room_type: list[str] | str):
        for button in self.radio_buttons:
            if room_type == "ALL" or button.cget("text") == room_type:
                button.config(state="disabled")

    def enable_buttons(self):
        self.sign_out_button.config(state="normal")
        self.book_button.config(state="normal")
        self.view_bookings_button.config(state="normal")

        self.check_in_date.config(state="normal")
        self.check_out_date.config(state="normal")

        self.floor_selector.config(state="normal")
        self.check_in_date.config(state="normal")
        self.check_out_date.config(state="normal")

        self.enable_room_type("ALL")

    def disable_buttons(self):
        self.sign_out_button.config(state="disabled")
        self.book_button.config(state="disabled")
        self.view_bookings_button.config(state="disabled")

        self.check_in_date.config(state="disabled")
        self.check_out_date.config(state="disabled")

        self.floor_selector.config(state="disabled")

        self.disable_room_type("ALL")

    def new_booking(self):
        floor = self.selected_floor.get()
        room = self.selected_room_type.get()
        check_in = self.check_in_date.get_date()
        check_out = self.check_out_date.get_date()

        self.update_exceptions()
        self.update_room_availability()

        if self.exception_label.cget("text"):
            messagebox.showerror("Error", self.exception_label.cget("text"))
            return

        self.disable_buttons()
        new_booking_gui = NewBookingGUI(room, floor, check_in, check_out)
        new_booking_gui.root.wait_window()

        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()

        self.enable_buttons()
        self.update_exceptions()
        self.update_room_availability()

    def view_bookings(self):
        self.disable_buttons()
        view_bookings_gui = ViewBookingsGUI()
        view_bookings_gui.root.wait_window()

        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()

        self.enable_buttons()
        self.update_exceptions()
        self.update_room_availability()

        if self.selected_floor.get() == "Select Floor":
            self.disable_room_type("ALL")
            self.book_button.config(state="disabled")

    def sign_out(self):
        Account.sign_out()

        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()

        self.root.destroy()
        self.main_window.root.deiconify()

    def exit(self):
        AccountData.save_accounts()
        HotelData.save_hotel_data()
        ReservationData.save_reservation_data()
        self.root.destroy()
        self.main_window.root.destroy()
