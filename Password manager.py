# task3_password_manager.py
from cryptography.fernet import Fernet
import os, json

KEY_FILE = "key.key"
DATA_FILE = "passwords.json"

# Key create / load
if not os.path.exists(KEY_FILE):
    key = Fernet.generate_key()
    open(KEY_FILE, "wb").write(key)
else:
    key = open(KEY_FILE, "rb").read()

fernet = Fernet(key)

def load_data():
    if os.path.exists(DATA_FILE):
        return json.load(open(DATA_FILE))
    return {}

def save_data(data):
    json.dump(data, open(DATA_FILE, "w"), indent=4)

while True:
    print("\n1. Add Password  2. View Password  3. Exit")
    choice = input("Choice: ")

    if choice == "1":
        site = input("Site name: ")
        password = input("Password: ")
        encrypted = fernet.encrypt(password.encode()).decode()
        data = load_data()
        data[site] = encrypted
        save_data(data)
        print("Saved & Encrypted!")

    elif choice == "2":
        site = input("Site name: ")
        data = load_data()
        if site in data:
            decrypted = fernet.decrypt(data[site].encode()).decode()
            print(f"{site} password: {decrypted}")
        else:
            print("Site dorakaledu.")

    elif choice == "3":
        break
