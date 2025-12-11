# This function file check for the validation for the password

from getpass import getpass
from menu import menu
from data import users

filename = "users.txt"

try:
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                username, password = line.split(",", 1)
                users[username] = password
except FileNotFoundError:
    users = {}


def pass_checker(password):
    """Check if password is strong"""
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    specials = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"
    has_special = any(c in specials for c in password)
    return len(password) >= 8 and has_upper and has_lower and has_digit and has_special


def register():
    print("\nRegister")
    username = input("Choose a username: ").strip()
    if username in users:
        print("Username already exists!")
        return

    password = getpass("Choose a password: ").strip()
    if not pass_checker(password):
        print(
            "Weak password! Must be 8+ chars, with upper, lower, digit, special char."
        )
        return

    users[username] = password

    with open(filename, "a") as f:
        f.write(f"{username},{password}\n")

    print("Registration successful!\n")
    return menu()


def login():
    print("\nLogin")
    attempts = 0
    while attempts < 3:
        username = input("Username: ").strip()
        password = getpass("Password: ").strip()

        if username in users and users[username] == password:
            print(f"Login successful! Welcome, {username}")
            return menu()
        else:
            attempts += 1
            print(f"Incorrect username or password! ({attempts}/3)")

    print("Access denied! Too many failed attempts.")
