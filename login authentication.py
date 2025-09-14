import json
import os

# File to store user data
USER_FILE = "users.json"


# Load users from file
def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as f:
        return json.load(f)


# Save users to file
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)


# Register a new user
def register():
    users = load_users()
    username = input("Enter username: ")

    if username in users:
        print("❌ Username already exists. Try another.")
        return

    password = input("Enter password: ")
    users[username] = password
    save_users(users)
    print("✅ Registration successful!")


# Login user
def login():
    users = load_users()
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("✅ Login successful!")
        secured_page(username)
    else:
        print("❌ Invalid username or password.")


# Secured page (only after login)
def secured_page(username):
    print(f"\n🔒 Welcome {username}, you have accessed the secured page!")
    print("Here is some confidential content 🚀\n")


# Main menu
def main():
    while True:
        print("\n--- Simple Login System ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
