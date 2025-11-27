from network.ping_test import ping_target
from system.system_info import get_system_info
from users.user_manager import list_users, add_user, delete_user

def menu():
    print("\n=== IT AUTOMATION TOOLKIT ===")
    print("1) Ping Test")
    print("2) System Information")
    print("3) List Users")
    print("4) Add User")
    print("5) Delete User")
    print("0) Exit")

while True:
    menu()
    choice = input("\nSelect: ")

    if choice == "1":
        target = input("Enter host (e.g., 8.8.8.8): ")
        ping_target(target)

    elif choice == "2":
        print("\nSystem Information:")
        print(get_system_info())

    elif choice == "3":
        list_users()

    elif choice == "4":
        username = input("Username: ")
        add_user(username)

    elif choice == "5":
        username = input("Username to delete: ")
        delete_user(username)

    elif choice == "0":
        break

    else:
        print("Invalid selection")
