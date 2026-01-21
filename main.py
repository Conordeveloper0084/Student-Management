from models import Admin, Teacher, Student
from storage import get_user_by_username
from ui import admin_menu, teacher_menu, student_menu


USERS_FILE = "data/users.json"


def login():
    print("\n=== Student Management System ===")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    user_id, user_data = get_user_by_username(USERS_FILE, username)

    if not user_data:
        print("User not found.")
        return None

    if user_data["password"] != password:
        print("Incorrect password.")
        return None

    role = user_data["role"]

    if role == "Admin":
        return Admin(user_id, username, password)
    elif role == "Teacher":
        return Teacher(user_id, username, password)
    elif role == "Student":
        return Student(user_id, username, password)

    return None


def main():
    while True:
        user = login()
        if not user:
            choice = input("Try again? (y/n): ").lower()
            if choice != "y":
                break
            continue

        if user.role == "Admin":
            admin_menu(user)
        elif user.role == "Teacher":
            teacher_menu(user)
        elif user.role == "Student":
            student_menu(user)


if __name__ == "__main__":
    main()