import pickle

ACCOUNTS = []

# change this to use pickle
class AccountData:
    @staticmethod
    def accounts() -> list:
        return ACCOUNTS

    @staticmethod
    def save_accounts() -> None:
        with open("data/account.pkl", "wb") as file:
            pickle.dump(ACCOUNTS, file)

    @staticmethod
    def read_accounts() -> None:
        global ACCOUNTS
        try:
            with open("data/account.pkl", "rb") as file:
                ACCOUNTS = pickle.load(file)
        except FileNotFoundError:
            print("Accounts could not be loaded.")