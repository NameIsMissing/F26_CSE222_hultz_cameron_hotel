import bcrypt

# These should not be able to be written to outside of the Account class.
# Use the methods in the Account class to read from them.
account_list: list[Account] = []
active_account: Account | None = None

class Account:

    def __init__(self, username: str, password: str, password_type: str = "text") -> None:
        self.username = username

        if password_type == "text":
            password_bytes = password.encode('utf-8')
            self.password_hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        elif password_type == "hash":
            self.password_hash = password.encode('utf-8')

        account_list.append(self)

    @staticmethod
    def get_active_account() -> Account | None:
        return active_account

    @staticmethod
    def sign_out() -> None:
        global active_account
        active_account = None

    @staticmethod
    def authenticate(username: str, password: str) -> bool:
        account = Account.get_account_with_username(username)

        if account is not None:
            password_bytes = password.encode('utf-8')
            correct_password = bcrypt.checkpw(password_bytes, account.password_hash)

            if correct_password:
                global active_account
                active_account = account
                return True
        
        return False

    @staticmethod
    def store_accounts() -> None:
        from data.account_data import AccountData
        AccountData.store_accounts(account_list)

    @staticmethod
    def get_account_with_username(username: str) -> Account | None:
        for account in account_list:
            if account.username == username:
                return account
        return None
    
    @staticmethod
    def is_username_taken(username: str) -> bool:
        for account in account_list:
            if account.username == username:
                return True
        return False

    @staticmethod
    # Logic for password validation is stored here for maintainability.
    def is_valid_password(password: str) -> bool:
        over_nine_chars = len(password) >= 9
        has_uppercase = any(char.isupper() for char in password)
        has_lowecase = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)

        return (over_nine_chars and has_uppercase and has_lowecase and has_digit)
