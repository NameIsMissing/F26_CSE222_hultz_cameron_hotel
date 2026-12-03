import logging
import pickle
from tkinter import messagebox

ACCOUNTS = []
corrupted_file = False

class AccountData:
    @staticmethod
    def accounts() -> list:
        return ACCOUNTS

    @staticmethod
    def save_accounts() -> None:
        global corrupted_file
        
        if not corrupted_file:
            print("Saving accounts data...")
            with open("data/account.pkl", "wb") as file:
                pickle.dump(ACCOUNTS, file)
            print("Accounts data saved successfully.")
        else:
            print("Accounts data not saved due to an existing corrupted file.")
            # Yes/no if they want to overwrite the corrupted file
            result = messagebox.askyesno("Corrupted File",
                "The accounts file was unreadable when the program started and may be corrupted. " +
                "Do you want to overwrite the file with new data? This will overwrite the existing file." +
                "If you choose 'No', the program will exit without saving any data.")

            if result:
                print("Overwriting corrupted file...")
                corrupted_file = False
                AccountData.save_accounts()
            else:
                print("Accounts data not saved.")

    @staticmethod
    def read_accounts() -> None:
        global ACCOUNTS
        try:
            print("Account data loading...")
            with open("data/account.pkl", "rb") as file:
                ACCOUNTS = pickle.load(file)
            print("Account data loaded successfully.")
        except (pickle.UnpicklingError, EOFError):
            global corrupted_file
            corrupted_file = True
            messagebox.showerror("Error", "Accounts file is corrupted or unreadable. Unable to load accounts.")

        except FileNotFoundError:
            print("No accounts data file found, a new file will be created.")