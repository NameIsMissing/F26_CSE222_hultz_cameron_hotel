class Account:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    @staticmethod
    # Logic for password validation is stored here for maintainability.
    def is_valid_password(password: str) -> bool:
        over_nine_chars = len(password) > 9
        has_uppercase = any(char.isupper() for char in password)
        has_lowecase = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)

        return (over_nine_chars and has_uppercase and has_lowecase and has_digit)
