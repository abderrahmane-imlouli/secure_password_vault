from cryptography.fernet import Fernet
import json
import os

VAULT_FILE = "vault.json"
KEY_FILE = "secret.key"

vault = {}

# =========================
# Generate encryption key or ensure it exists
# =========================
def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
        print("Encryption key generated and saved to secret.key")
    else:
        print("Encryption key already exists.")

def load_key():
    return open(KEY_FILE, "rb").read()

# =========================
# Load vault data from file
# =========================
def load_data():
    global vault
    if os.path.exists(VAULT_FILE):
        with open(VAULT_FILE, "r") as file:
            vault = json.load(file)
        print("Data loaded successfully.")
    else:
        print("No saved data found. Starting with an empty vault.")

# =========================
# Save vault data to file
# =========================
def save_data():
    with open(VAULT_FILE, "w") as file:
        json.dump(vault, file, indent=4)
    print("Data saved successfully.")

# =========================
# Add a new account with encrypted password
# =========================
def add_account():
    service = input("Enter service name: ").strip().lower()
    if service in vault:
        print("Account already exists.")
        return
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    f = Fernet(load_key())
    encrypted_password = f.encrypt(password.encode()).decode()  # Encrypt password

    vault[service] = {"username": username, "password": encrypted_password}
    print(f"Account for '{service}' added successfully.")

# =========================
# Display all accounts without revealing passwords
# =========================
def display_accounts():
    if not vault:
        print("No accounts stored yet.")
        return
    print("\n=== Stored Accounts ===")
    for service, info in vault.items():
        print(f"{service} → user: {info['username']} | password: {'*' * 8}")
    print("========================")

# =========================
# Reveal password for a specific service
# =========================
def reveal_password():
    service = input("Enter service name to reveal password: ").strip().lower()
    if service in vault:
        f = Fernet(load_key())
        decrypted_password = f.decrypt(vault[service]['password'].encode()).decode()  # Decrypt
        print(f"Password for '{service}' is: {decrypted_password}")
    else:
        print("Account not found.")

# =========================
# Search for a specific account (password hidden)
# =========================
def search_account():
    service = input("Enter service name to search: ").strip().lower()
    if service in vault:
        info = vault[service]
        print(f"{service} → user: {info['username']} | password: {'*' * 8}")
    else:
        print("Account not found.")

# =========================
# Main program loop
# =========================
def main():
    generate_key()  # Ensure encryption key exists
    load_data()  

    while True:
        print("""
===== Mini Password Vault =====
1. Add a new account
2. Display all accounts
3. Search for an account
4. Save data
5. Load data
6. Reveal password for a service
0. Exit
===============================
""")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_account()
        elif choice == "2":
            display_accounts()
        elif choice == "3":
            search_account()
        elif choice == "4":
            save_data()
        elif choice == "5":
            load_data()
        elif choice == "6":
            reveal_password()
        elif choice == "0":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# =========================
# Run the program
# =========================
if __name__ == "__main__":
    main()