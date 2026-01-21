from storage import add_user
from decorators import require_role, log_action

from storage import (
    record_attendance,
    add_grade,
    get_attendance,
    get_grades,
    calculate_attendance_percentage,
    calculate_average_grade
)

from storage import (
    generate_student_report_txt,
    generate_class_summary_csv,
    load_data
)
from datetime import date

def get_choice(prompt, valid_choices):
    """
    Gets validated user input from console.
    """
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please try again.")


@require_role("Admin")
@log_action("Create User")
def admin_create_user(admin_user):
    print("\nCreate New User")
    user_id = input("Enter user ID: ").strip()
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    role = get_choice(
        "Enter role (Admin/Teacher/Student): ",
        ["Admin", "Teacher", "Student"]
    )

    add_user("data/users.json", user_id, username, password, role)
    print("User created successfully.")

@require_role("Admin")
@log_action("View Logs")
def admin_view_logs(admin_user):
    log_file = "logs/system.log"
    try:
        with open(log_file, "r", encoding="utf-8") as file:
            logs = file.readlines()

        if not logs:
            print("Log file is empty.")
            return

        print("\n--- System Logs ---")
        for line in logs[-20:]:
            print(line.strip())
    except FileNotFoundError:
        print("No log file found. No actions have been logged yet.")

def admin_menu(admin_user):
    while True:
        admin_user.show_menu()
        choice = get_choice("Select option: ", ["1", "2", "3", "4", "0"])

        if choice == "1":
            admin_create_user(admin_user)
        elif choice == "2":
            print("Delete user feature not implemented yet.")
        elif choice == "3":
            print("Reset password feature not implemented yet.")
        elif choice == "4":
            admin_view_logs(admin_user)
        elif choice == "0":
            print("Logging out...")
            break


def teacher_menu(teacher_user):
    while True:
        teacher_user.show_menu()
        choice = get_choice("Select option: ", ["1", "2", "3", "4", "0"])

        if choice == "1":
            teacher_record_attendance(teacher_user)
        elif choice == "2":
            teacher_add_grade(teacher_user)
        elif choice == "3":
            teacher_view_analytics(teacher_user)
        elif choice == "4":
            print("\n1. Generate student report (TXT)")
            print("2. Generate class summary report (CSV)")
            sub_choice = get_choice("Select option: ", ["1", "2"])

            if sub_choice == "1":
                teacher_generate_student_report(teacher_user)
            elif sub_choice == "2":
                teacher_generate_class_report(teacher_user)

        elif choice == "0":
            print("Logging out...")
            break


def student_menu(student_user):
    while True:
        student_user.show_menu()
        choice = get_choice("Select option: ", ["1", "2", "3", "0"])

        if choice == "1":
            student_view_attendance(student_user)
        elif choice == "2":
            student_view_grades(student_user)
        elif choice == "3":
            student_view_status(student_user)
        elif choice == "0":
            print("Logging out...")
            break

def teacher_record_attendance(teacher_user):
    student_id = input("Enter student ID: ").strip()
    today = date.today().isoformat()
    status = get_choice(
        "Attendance (Present/Absent): ",
        ["Present", "Absent"]
    )

    record_attendance("data/attendance.json", student_id, today, status)
    print("Attendance recorded successfully.")

def teacher_add_grade(teacher_user):
    student_id = input("Enter student ID: ").strip()
    assignment = input("Enter assignment name: ").strip()

    while True:
        try:
            score = int(input("Enter score (0-100): "))
            if 0 <= score <= 100:
                break
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

    add_grade("data/grades.json", student_id, assignment, score)
    print("Grade added successfully.")

def teacher_view_analytics(teacher_user):
    student_id = input("Enter student ID: ").strip()

    attendance = get_attendance("data/attendance.json", student_id)
    grades = get_grades("data/grades.json", student_id)

    attendance_percentage = calculate_attendance_percentage(attendance)
    average_grade = calculate_average_grade(grades)

    print("\n--- Student Analytics ---")
    print(f"Attendance: {attendance_percentage:.2f}%")
    print(f"Average grade: {average_grade:.2f}")

    if attendance_percentage < 70 or average_grade < 60:
        print("Academic status: At Risk")
    else:
        print("Academic status: Good Standing")


def student_view_attendance(student_user):
    student_id = student_user._user_id

    attendance = get_attendance("data/attendance.json", student_id)

    if not attendance:
        print("No attendance records found.")
        return

    print("\n--- Attendance History ---")
    for record in attendance:
        print(f"{record['date']} - {record['status']}")

    percentage = calculate_attendance_percentage(attendance)
    print(f"Attendance percentage: {percentage:.2f}%")


def student_view_grades(student_user):
    student_id = student_user._user_id

    grades = get_grades("data/grades.json", student_id)

    if not grades:
        print("No grades available.")
        return

    print("\n--- Grades ---")
    for grade in grades:
        print(f"{grade['assignment']}: {grade['score']}")

    average = calculate_average_grade(grades)
    print(f"Average grade: {average:.2f}")

def student_view_status(student_user):
    student_id = student_user._user_id

    attendance = get_attendance("data/attendance.json", student_id)
    grades = get_grades("data/grades.json", student_id)

    attendance_percentage = calculate_attendance_percentage(attendance)
    average_grade = calculate_average_grade(grades)

    print("\n--- Academic Status ---")
    print(f"Attendance: {attendance_percentage:.2f}%")
    print(f"Average grade: {average_grade:.2f}")

    if attendance_percentage < 70 or average_grade < 60:
        print("Status: At Risk")
    else:
        print("Status: Good Standing")


def teacher_generate_student_report(teacher_user):
    student_id = input("Enter student ID: ").strip()

    attendance = get_attendance("data/attendance.json", student_id)
    grades = get_grades("data/grades.json", student_id)

    attendance_percentage = calculate_attendance_percentage(attendance)
    average_grade = calculate_average_grade(grades)

    filename = generate_student_report_txt(
        student_id,
        attendance,
        grades,
        attendance_percentage,
        average_grade
    )

    print(f"Student report generated: {filename}")

def teacher_generate_class_report(teacher_user):
    attendance_data = load_data("data/attendance.json")
    grades_data = load_data("data/grades.json")

    filename = generate_class_summary_csv(attendance_data, grades_data)
    print(f"Class summary report generated: {filename}")