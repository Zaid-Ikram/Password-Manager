import json
from cryptography.fernet import Fernet

database = "passwords.json"
key_file = "key.key"

# Load or create encryption key
def load_key():
    try:
        with open(key_file, "rb") as file:
            return file.read()
    except FileNotFoundError:
        key = Fernet.generate_key()
        with open(key_file, "wb") as file:
            file.write(key)
        return key

# Initialize encryption
key = load_key()
f = Fernet(key)

# Load data from file
def load_data():
    try:
        with open(database, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Save data to file
def save_data(passwords):
    with open(database, 'w') as file:
        json.dump(passwords, file, indent=4)

# Show list of data
def list_password(passwords):
    if not passwords:
        print("\nNo passwords found")
        return
    print("\n" + "-" * 70)
    for i, entry in enumerate(passwords, start=1):
        try: 
            decrypted_password = f.decrypt(entry['password'].encode()).decode()
        except Exception:
            decrypted_password = "[Error: cannot decrypt]"
        print(
            f"\n{i}. Website: {entry['website']}\nUsername: {entry['username']}\nPassword: {decrypted_password}"
        )
    print("-" * 70)

# Add new data
def add_password(passwords):
    website = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")
    encrypted_password = f.encrypt(password.encode()).decode()
    passwords.append({"website": website, "username": username, "password": encrypted_password})
    save_data(passwords)
    print("\nAdded successfully!")

# Search data from file
def search_password(passwords):
    search = input("Enter Website/Username to search: ").lower()
    print("\n" + "-" * 70)
    found = False

    for i, entry in enumerate(passwords, start=1):
        if search in entry['website'].lower() or search in entry['username'].lower():
            print(f"{i}. Website:  {entry['website']}\nUsername: {entry['username']}\nPassword: {entry['password']}")
            found = True

    if not found:
        print("No password found")
    print("-" * 70)

# Update data from file
def update_password(passwords):
    list_password(passwords)
    index = int(input("Enter number to delete: "))
    if 1<= index <=len(passwords):
        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")
        passwords[index - 1] = {"website": website, "username": username, "password": password}
        save_data(passwords)
        print("\nUpdated successfully!")

# Delete data from file
def delete_password(passwords):
    list_password(passwords)
    index = int(input("\nEnter number to delete: "))
    if 1<= index <=len(passwords):
        del passwords[index - 1]
        save_data(passwords)
        print("\nDeleted successfully!")

# Main Function
def main():
    passwords = load_data()    
    while True:
        print("\nPassword Manager | Choose an option")
        print("1. List all passwords")
        print("2. Add new password")
        print("3. Search password")
        print("4. Update password")
        print("5. Delete password")
        print("6. Exit")
        choice = input("Enter choice: ")

        match choice:
            case "1":
                list_password(passwords)
            case "2":
                add_password(passwords)
            case "3":
                search_password(passwords)
            case "4":
                update_password(passwords)
            case "5":
                delete_password(passwords)
            case "6":
                break
            case _:
                print("\nInvalid Choice")

if __name__ == "__main__":
    main()