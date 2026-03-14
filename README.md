
````markdown
# Mini Password Vault 

A simple **Python-based password manager** that securely stores your account credentials using encryption (`cryptography` library). Designed to manage your accounts safely from the terminal.

---

## Features

- Add new accounts with **encrypted passwords**.
- Display all stored accounts (passwords hidden).
- Search for an account without revealing the password.
- Reveal the password for a specific account only when needed.
- Save and load vault data to/from a JSON file.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/mini-password-vault.git
cd secure-password-vault
````

2. Install required library:

```bash
pip install cryptography
```

---

## Usage

Run the program:

```bash
python secure_password_vault.py
```

Menu options:

1. Add a new account
2. Display all accounts
3. Search for an account
4. Save data
5. Load data
6. Reveal password for a service
7. Exit

**Note:** Passwords are encrypted in `vault.json`. The encryption key is stored in `secret.key` (keep it safe!).

---

## Security

* All passwords are encrypted using `Fernet` symmetric encryption.
* The vault file (`vault.json`) never stores passwords in plain text.
* The encryption key (`secret.key`) **should never be shared or uploaded**.

---
## Screenshots 

### Add & save Accounts
![Add and save](assets/add_acc_and_save_data.png)

### Display accounts & Reveal Password
![Display accounts and Reveal pass](assets/display_acc_and_reveal_pass.png)

### load data & search Accounts
![load and search](assets/load_data_and_search_acc.png)

### Vault JSON File
![Vault JSON](assets/json_example.png)