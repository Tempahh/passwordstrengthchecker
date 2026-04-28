from enum import Enum

class PasswordStrength(Enum):
    TOO_SHORT = "Password is too short. It should be at least 12 characters long."
    WEAK = "Password is weak. Consider using a longer password with a mix of characters and special symbols."
    STRONG = "Password is strong. Good job!"
    LONG = "Password is too long. It should be no more than 16 characters long."


def check_password_strength(password: str) -> str:
    if not checkPasswordLengthShort(password):
        return PasswordStrength.TOO_SHORT.value
    
    if not checkPasswordLengthLong(password):
        return PasswordStrength.LONG.value

    if not (
        checkPasswordSpecialCharacters(password)
        and checkPasswordLowerCase(password)
        and checkPasswordUpperCase(password)
        and checkPasswordDigits(password)
    ):
        return PasswordStrength.WEAK.value

    return PasswordStrength.STRONG.value

def checkPasswordLengthShort(password: str) -> bool:
    """
    Check if the password meets the minimum length requirement.
    """
    return True if len(password) >= 12 else False

def checkPasswordLengthLong(password: str) -> bool:
    """
    Check if the password is too long (more than 128 characters).
    """
    return True if len(password) <= 16 else False

def checkPasswordUpperCase(password: str) -> bool:
    """
    Check if the password contains at least one uppercase letter.
    """
    return any(char.isupper() for char in password)

def checkPasswordLowerCase(password: str) -> bool:
    """
    Check if the password contains at least one lowercase letter.
    """
    return any(char.islower() for char in password)

def checkPasswordDigits(password: str) -> bool:
    """
    Check if the password contains at least one digit.
    """
    return any(char.isdigit() for char in password)

def checkPasswordSpecialCharacters(password: str) -> bool:
    """
    Check if the password contains at least one special character.
    """
    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.?/"
    return any(char in special_characters for char in password)

if __name__ == "__main__":
    password = input("Enter a password to check its strength: ")
    strength_message = check_password_strength(password)
    print(strength_message)