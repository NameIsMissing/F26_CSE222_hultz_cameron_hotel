import tkinter as tk

class AccountGUI:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title("Account Creation")
        self.root.geometry("400x200")
        self.root.resizable(False, False)

        for i in range(3):
            self.root.columnconfigure(i, weight=1)
            self.root.rowconfigure(i, weight=1)

        tk.Label(self.root, text="Account Creation", font=("Helvetica", 16)).grid(
            row=0, column=0, columnspan=3
        )

        tk.Label(self.root, text="Username:").grid(row=1, column=0, sticky="e")
        self.username_entry = tk.Entry(self.root).grid(row=1, column=1)

        tk.Label(self.root, text="Password:").grid(row=2, column=0, sticky="e")
        self.password_entry = tk.Entry(self.root, show="*").grid(row=2, column=1)