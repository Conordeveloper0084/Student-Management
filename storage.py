import json
import os

def load_data(file_path):
    """
    Loads data from a JSON file.
    If the file does not exist or is empty, returns an empty dictionary.
    """
    if not os.path.exists(file_path):
        return {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {}


def save_data(file_path, data):
    """
    Saves data to a JSON file.
    """
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def add_user(file_path, user_id, username, password, role):
    data = load_data(file_path)

    data[user_id] = {
        "username": username,
        "password": password,
        "role": role
    }

    save_data(file_path, data)


def get_user_by_username(file_path, username):
    data = load_data(file_path)

    for user_id, user_info in data.items():
        if user_info["username"] == username:
            return user_id, user_info

    return None, None

# ---------- ATTENDANCE ----------

def record_attendance(file_path, student_id, date, status):
    data = load_data(file_path)

    if student_id not in data:
        data[student_id] = []

    data[student_id].append({
        "date": date,
        "status": status
    })

    save_data(file_path, data)


def get_attendance(file_path, student_id):
    data = load_data(file_path)
    return data.get(student_id, [])


def calculate_attendance_percentage(attendance_records):
    if not attendance_records:
        return 0

    present_days = sum(
        1 for record in attendance_records if record["status"] == "Present"
    )

    return (present_days / len(attendance_records)) * 100


# ---------- GRADES ----------

def add_grade(file_path, student_id, assignment, score):
    data = load_data(file_path)

    if student_id not in data:
        data[student_id] = []

    data[student_id].append({
        "assignment": assignment,
        "score": score
    })

    save_data(file_path, data)


def get_grades(file_path, student_id):
    data = load_data(file_path)
    return data.get(student_id, [])


def calculate_average_grade(grades):
    if not grades:
        return 0

    total = sum(g["score"] for g in grades)
    return total / len(grades)


import csv
from datetime import datetime


def generate_student_report_txt(student_id, attendance, grades, attendance_percentage, average_grade):
    os.makedirs("reports", exist_ok=True)

    filename = f"reports/student_report_{student_id}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Student Academic Report\n")
        file.write("------------------------\n")
        file.write(f"Student ID: {student_id}\n")
        file.write(f"Generated on: {datetime.now()}\n\n")

        file.write("Attendance Records:\n")
        if attendance:
            for record in attendance:
                file.write(f"{record['date']} - {record['status']}\n")
        else:
            file.write("No attendance records found.\n")

        file.write(f"\nAttendance Percentage: {attendance_percentage:.2f}%\n\n")

        file.write("Grades:\n")
        if grades:
            for grade in grades:
                file.write(f"{grade['assignment']}: {grade['score']}\n")
        else:
            file.write("No grades available.\n")

        file.write(f"\nAverage Grade: {average_grade:.2f}\n")

        if attendance_percentage < 70 or average_grade < 60:
            file.write("Academic Status: At Risk\n")
        else:
            file.write("Academic Status: Good Standing\n")

    return filename


def generate_class_summary_csv(attendance_data, grades_data):
    os.makedirs("reports", exist_ok=True)

    filename = f"reports/class_summary_{datetime.now().date()}.csv"

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Student ID",
            "Attendance Percentage",
            "Average Grade",
            "Academic Status"
        ])

        student_ids = set(attendance_data.keys()) | set(grades_data.keys())

        for student_id in student_ids:
            attendance = attendance_data.get(student_id, [])
            grades = grades_data.get(student_id, [])

            attendance_percentage = calculate_attendance_percentage(attendance)
            average_grade = calculate_average_grade(grades)

            status = "At Risk" if attendance_percentage < 70 or average_grade < 60 else "Good Standing"

            writer.writerow([
                student_id,
                f"{attendance_percentage:.2f}",
                f"{average_grade:.2f}",
                status
            ])

    return filename