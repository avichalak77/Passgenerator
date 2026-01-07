import random
import string

def show_welcome():
    print("=" * 50)
    print("        🔐 RANDOM PASSWORD GENERATOR 🔐")
    print("=" * 50)
    print("This program generates strong random passwords")
    print("based on your selected preferences.\n")

def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (minimum 4): "))
            if length >= 4:
                return length
            else:
                print("Password length should be at least 4.")
        except ValueError:
            print("Please enter a valid number.")

def get_user_preferences():
    include_letters = input("Include letters (y/n): ").lower()
    include_numbers = input("Include numbers (y/n): ").lower()
    include_symbols = input("Include symbols (y/n): ").lower()
    return include_letters, include_numbers, include_symbols

def build_character_pool(letters, numbers, symbols):
    pool = ""
    if letters == 'y':
        pool += string.ascii_letters
    if numbers == 'y':
        pool += string.digits
    if symbols == 'y':
        pool += string.punctuation
    return pool

def generate_password(length, pool):
    password = ""
    for i in range(length):
        password += random.choice(pool)
    return password

def check_strength(password):
    strength = "Weak"
    if len(password) >= 8:
        strength = "Medium"
    if len(password) >= 12:
        strength = "Strong"
    return strength

def ask_again():
    choice = input("\nDo you want to generate another password? (y/n): ").lower()
    return choice == 'y'

def main():
    show_welcome()
    while True:
        length = get_password_length()
        letters, numbers, symbols = get_user_preferences()
        char_pool = build_character_pool(letters, numbers, symbols)
        if char_pool == "":
            print("\nError: Select at least one character type.")
            continue
        password = generate_password(length, char_pool)
        strength = check_strength(password)
        print("\nGenerated Password:", password)
        print("Password Strength:", strength)
        if not ask_again():
            print("\nThank you for using Password Generator!")
            break

main()
