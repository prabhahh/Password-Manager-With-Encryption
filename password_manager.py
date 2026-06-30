from cryptography.fernet import Fernet
import json
import os

# Generate key if it doesn't exist
if not os.path.exists("secret.key"):
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

# Load key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

# Load existing passwords
if os.path.exists("passwords.json"):
    with open("passwords.json", "r") as file:
        passwords = json.load(file)
else:
    passwords = {}

while True:
    print("\nPassword Manager")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")

        encrypted = cipher.encrypt(password.encode()).decode()

        passwords[website] = {
            "username": username,
            "password": encrypted
        }

        with open("passwords.json", "w") as file:
            json.dump(passwords, file, indent=4)

        print("Password saved successfully!")

    elif choice == "2":
        if not passwords:
            print("No passwords saved.")
        else:
            for website, details in passwords.items():
                decrypted = cipher.decrypt(details["password"].encode()).decode()
                print(f"\nWebsite: {website}")
                print(f"Username: {details['username']}")
                print(f"Password: {decrypted}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")