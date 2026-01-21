from abc import ABC, abstractmethod


class User(ABC):
    """
    Abstract base class for all users in the system.
    """

    def __init__(self, user_id, username, password, role):
        self._user_id = user_id
        self._username = username
        self._password = password
        self._role = role

    @property
    def username(self):
        return self._username

    @property
    def role(self):
        return self._role

    def check_password(self, password):
        return self._password == password

    @abstractmethod
    def show_menu(self):
        pass


class Admin(User):
    def __init__(self, user_id, username, password):
        super().__init__(user_id, username, password, role="Admin")

    def show_menu(self):
        print("\n--- Admin Menu ---")
        print("1. Create user")
        print("2. Delete user")
        print("3. Reset password")
        print("4. View logs")
        print("0. Logout")


class Teacher(User):
    def __init__(self, user_id, username, password):
        super().__init__(user_id, username, password, role="Teacher")

    def show_menu(self):
        print("\n--- Teacher Menu ---")
        print("1. Record attendance")
        print("2. Add or update grades")
        print("3. View student analytics")
        print("4. Generate reports")
        print("0. Logout")


class Student(User):
    def __init__(self, user_id, username, password):
        super().__init__(user_id, username, password, role="Student")

    def show_menu(self):
        print("\n--- Student Menu ---")
        print("1. View attendance history")
        print("2. View grades and average")
        print("3. View academic status")
        print("0. Logout")