from application.account import Account

class AccountData:

    @staticmethod
    def store_accounts() -> None:
        accounts = Account.account_list
        with open("data/vault.txt", "w") as file:
            print("Storing accounts")
            for account in accounts:
                file.write(f"{account.username},{account.password_hash.decode('utf-8')}\n")

    @staticmethod
    def read_accounts() -> list[Account]:
        accounts = []
        with open("data/vault.txt", "r") as file:
            for line in file:
                username, password_hash = line.strip().split(",")
                account = Account(username, password_hash, password_type="hash")
                accounts.append(account)
        return accounts

    