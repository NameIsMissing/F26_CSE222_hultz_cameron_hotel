import bcrypt

class Account:
    def __init__(self, username: str, password: str) -> None:
        self.username = username

        password_bytes = password.encode('utf-8')
        self.password_hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

    # This function shouldn't be structured like this, but I am still working on how the account objects will work so I will update this later.
    def authenticate(self, username: str, password: str) -> bool:
        correct_username = self.username == username
        
        password_bytes = password.encode('utf-8')
        correct_password = bcrypt.checkpw(password_bytes, self.password_hash)

        return (correct_username and correct_password)


    @staticmethod
    # Logic for password validation is stored here for maintainability.
    def is_valid_password(password: str) -> bool:
        over_nine_chars = len(password) > 9
        has_uppercase = any(char.isupper() for char in password)
        has_lowecase = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)

        return (over_nine_chars and has_uppercase and has_lowecase and has_digit)
