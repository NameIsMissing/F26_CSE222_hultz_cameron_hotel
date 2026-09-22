import tkinter as tk

class AccountGUI:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("Account Creation")
        self.window.geometry("400x200")

        for i in range(3):
            self.window.columnconfigure(i, weight=1)
            self.window.rowconfigure(i, weight=1)

        tk.Label(self.window, text="Account Creation", font=("Helvetica", 16)).grid(
            row=0, column=0, columnspan=3
        )

        tk.Label(self.window, text="Username:").grid(row=1, column=0, sticky="e")
        self.username_entry = tk.Entry(self.window).grid(row=1, column=1)

        tk.Label(self.window, text="Password:").grid(row=2, column=0, sticky="e")
        self.password_entry = tk.Entry(self.window, show="*").grid(row=2, column=1)