import tkinter as tk
from tkinter import ttk

from gui.account_gui import AccountGUI
from gui.login_gui import LoginGUI

class MainWindow:
    def __init__(self):
        root = tk.Tk()
        root.title("Hotel Management System")
        root.geometry("600x400")

        for i in range(3):
            root.columnconfigure(i, weight=1)
            root.rowconfigure(i, weight=1)

        tk.Label(root, text="Hotel Management System", font=("Helvetica", 16), background="lightgray").grid(
            row=0, column=1
        )
        
        ttk.Button(root, text="Login", command=lambda: LoginGUI()).grid(
            row=2, column=1, sticky="w", padx=50
        )
        
        ttk.Button(root, text="Create Account", command=lambda: AccountGUI()).grid(
            row=2, column=1
        )
        
        ttk.Button(root, text="Exit", command=root.quit).grid(
            row=2, column=1, sticky="e", padx=50
        )