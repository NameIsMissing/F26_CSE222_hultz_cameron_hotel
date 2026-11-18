from application.account import Account

# change this to use pickle
class AccountData:

    @staticmethod
    def store_accounts(accounts: list[Account]) -> None:
        with open("data/vault.txt", "w") as file:
            for account in accounts:
                file.write(f"{account.username},{account.password_hash.decode('utf-8')}\n")

    @staticmethod
    def read_accounts() -> list[Account]:
        accounts = []

        try:
            with open("data/vault.txt", "r") as file:
                for line in file:
                    username, password_hash = line.strip().split(",")
                    account = Account(username, password_hash, password_type="hash")
                    accounts.append(account)
        except FileNotFoundError:
            print("Accounts could not be loaded.")

            # File doesnt exist so create it
            with open("data/vault.txt", "w") as file:
                pass
            
        return accounts

    