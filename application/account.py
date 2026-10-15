import bcrypt

# Accounts as an object are maybe not necessary, this may be changed in the future.
class Account:

    account_list: list[Account] = []

    # No checking for duplicate usernames yet
    def __init__(self, username: str, password: str, password_type: str = "text") -> None:
        self.username = username

        # Temporary solution? 
        if password_type == "text":
            password_bytes = password.encode('utf-8')
            self.password_hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        elif password_type == "hash":
            self.password_hash = password.encode('utf-8')



        Account.account_list.append(self)

    # This function shouldn't be structured like this, but I am still working on how the account objects will work so I will update this later.
    def authenticate(self, password: str) -> bool:
        password_bytes = password.encode('utf-8')
        correct_password = bcrypt.checkpw(password_bytes, self.password_hash)

        return correct_password

    @staticmethod
    def read_accounts():
        # Had to put this here to avoid a circular import
        from data.account_data import AccountData
        Account.account_list = AccountData.read_accounts()

    @staticmethod
    def is_username_taken(username: str) -> bool:
        for account in Account.account_list:
            if account.username == username:
                return True
        return False

    @staticmethod
    # Logic for password validation is stored here for maintainability.
    def is_valid_password(password: str) -> bool:
        over_nine_chars = len(password) > 8
        has_uppercase = any(char.isupper() for char in password)
        has_lowecase = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)

        return (over_nine_chars and has_uppercase and has_lowecase and has_digit)
