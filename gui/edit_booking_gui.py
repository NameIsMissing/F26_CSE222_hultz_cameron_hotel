import tkinter as tk

import gui.window_setup as WinUtils
from application.reservation import Reservation

# Should show a list of all the bookings a user has made with their account.
# Select booking from list
#          V
# View Details, Edit, Cancel

class EditBookingGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        WinUtils.setup_window(self.root, "Edit Booking", 400, 200)
        WinUtils.center_window(self.root)
        WinUtils.row_col_configure(self.root, 3, 3)
        scale = self.root.winfo_screenheight() / 1080
        