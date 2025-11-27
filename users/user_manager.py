import json

PATH = "users/users.json"

def load_users():
    try:
        with open(PATH, "r") as f:
            return json.load(f)
    except:
        return []

def save_users(users):
    with open(PATH, "w") as f:
        json.dump(users, f, indent=4)

def list_users():
    users = load_users()
    if not users:
        print("No users found.")
        return
    print("\nUsers:")
    for u in users:
        print("-", u)

def add_user(username):
    users = load_users()
    if username in users:
        print("User already exists.")
        return
    users.append(username)
    save_users(users)
    print("User added.")

def delete_user(username):
    users = load_users()
    if username not in users:
        print("User not found.")
        return
    users.remove(username)
    save_users(users)
    print("User deleted.")
