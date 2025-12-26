from auth.registration import register_user
from auth.login import login_user
from access_control.roles import require_admin
from system_log.event_logger import view_logs
from utils.helpers import sanitize_input
from auth.login import unlock_user

def main():
    print("=== Secure Authentication System ===")
    print("1. Register")
    print("2. Login")

    choice = sanitize_input(input("Select option: "))

    if choice == "1":
        username = sanitize_input(input("Enter username: "))
        password = input("Enter password: ")
        register_user(username, password)

    elif choice == "2":
        username = sanitize_input(input("Enter username: "))
        password = input("Enter password: ")

        role = login_user(username, password)

        if role:
            print(f"Logged in as {role}")

        if require_admin(username, role):
            print("\n--- Admin Menu ---")
            print("1. View System Logs")
            print("2. Unlock User Account")

            admin_choice = input("Admin option: ")

            if admin_choice == "1":
                print("\n--- System Logs ---")
                logs = view_logs()
                for log in logs:
                    print(log)

            elif admin_choice == "2":
                target_user = input("Enter username to unlock: ")
                unlock_user(target_user)

    else:
        print("Invalid option.")

if __name__ == "__main__":
    main()