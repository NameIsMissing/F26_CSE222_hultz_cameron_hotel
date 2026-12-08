import threading
import tkinter as tk
import datetime
from tkcalendar import DateEntry

import gui.window_utilities as WinUtils

from data.hotel_data import HotelData

class HotelStatusWindow:
    def __init__(self, source_button=None):
        self.root = tk.Toplevel()
        self.source_button = source_button

        WinUtils.setup_window(self.root, "Hotel Status", 250, 600)
        WinUtils.row_col_configure(self.root, 5, 2)
        self.root.protocol("WM_DELETE_WINDOW", self.exit)

        scale = self.root.winfo_screenheight() / 1080

        width = self.root.winfo_width()
        height = self.root.winfo_height()
        win_height = self.root.winfo_screenheight()
        win_width = self.root.winfo_screenwidth()
        x = int(((win_width // 2) - (width // 2)) + (500 * scale))
        y = (win_height // 2) - (height // 2)

        self.root.geometry(f"{width}x{height}+{x}+{y}")

        hotel = HotelData.hotel()

        label_frames = []

        self.availability_labels: dict[str, dict[str, tk.Label]] = {}

        for floor, room_types in hotel.items():
            label_frame = tk.LabelFrame(self.root, text=floor)
            label_frame.grid(row=len(label_frames), column=0, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
            label_frames.append(label_frame)

            self.availability_labels[floor] = {}

            WinUtils.row_col_configure(label_frame, len(room_types), 2)
            label_frame.config(bg=WinUtils.BG_COLOR, fg="white")

            i = 0
            for type, rooms in room_types.items():
                tk.Label(label_frame, text=f"{rooms[0].type}:", bg=WinUtils.BG_COLOR, fg="white").grid(
                    row=i, column=0, sticky="w", **WinUtils.PADDING
                )

                label = tk.Label(label_frame, text="Not Available", bg=WinUtils.BG_COLOR, fg="red")
                label.grid(row=i, column=1, sticky="e", **WinUtils.PADDING)

                self.availability_labels[floor][type] = label

                i += 1

        date_selector_options = [
            ("Check-in Date:", datetime.date.today()),
            ("Check-out Date:", datetime.date.today() + datetime.timedelta(days=1))
        ]

        self.date_selectors: list[DateEntry] = [None, None] #type: ignore

        for i, (text, date) in enumerate(date_selector_options):
            tk.Label(self.root, text=text, bg=WinUtils.BG_COLOR, fg="white").grid(
                row=i + 3, column=0, sticky="w", **WinUtils.PADDING
            )

            date_entry = DateEntry(
                self.root,
                width=12,
                background="darkblue",
                foreground="white",
                borderwidth=2,
                mindate=date,
                date_pattern="yyyy-mm-dd"
            )
            date_entry.grid(row=(i + 3), column=1, sticky="e", **WinUtils.PADDING)
            date_entry.bind("<<DateEntrySelected>>", lambda _: self.update_availability())
            date_entry.bind("<FocusOut>", lambda _: self.update_availability())

            self.date_selectors[i] = date_entry

        self.thread = threading.Thread(target=lambda: self.refresh(), daemon=True)
        self.thread.start()
 
        self.update_availability()

    def refresh(self):
        while True:
            threading.Event().wait(1)

            if self.root.winfo_exists() == 0:
                break

            self.update_availability()


    # TODO: update this like every one second using thredaing?
    def update_availability(self):
        in_date_entry = self.date_selectors[0]
        out_date_entry = self.date_selectors[1]

        if in_date_entry.get_date() >= out_date_entry.get_date():
            in_date_entry.set_date(datetime.date.today())
            out_date_entry.set_date(datetime.date.today() + datetime.timedelta(days=1))

        hotel = HotelData.hotel()

        for floor, room_types in hotel.items():
            for type, rooms in room_types.items():
                type_available = False

                for room in rooms:
                    if room.is_room_available(in_date_entry.get_date(), out_date_entry.get_date()):
                        type_available = True
                        break

                if type_available:
                    self.availability_labels[floor][type].config(text="Available", fg="green")
                else:
                    self.availability_labels[floor][type].config(text="Not Available", fg="red")

    def exit(self):
        if self.source_button is not None:
            self.source_button.config(state="normal")

        self.root.destroy()
