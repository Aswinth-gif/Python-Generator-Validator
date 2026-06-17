import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def validate_password(password):
    if (len(password) >= 8 and
        any(c.islower() for c in password) and
        any(c.isupper() for c in password) and
        any(c.isdigit() for c in password) and
        any(c in string.punctuation for c in password)):
        return "Strong Password"
    else:
        return "Weak Password"

length = int(input("Enter password length: "))
password = generate_password(length)
print("Generated Password:", password)

user_password = input("Enter a password to validate: ")
print(validate_password(user_password))
