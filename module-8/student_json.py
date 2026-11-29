
# Scott Young
# CSD 325 - Module 8: JSON Practice
# File: student_json.py
# Description: Reads student records from JSON,
# adds a new student, and saves the updated list.

import json


def print_students(students):
    """Display all students in the class list."""
    for student in students:
        print(
            f"{student['L_Name']}, {student['F_Name']} : "
            f"ID = {student['Student_ID']} , "
            f"Email = {student['Email']}"
        )


def main():
    # Load the original student list
    with open("student.json", "r") as file:
        students = json.load(file)

    print("\n--- ORIGINAL STUDENT LIST ---")
    print_students(students)

    # Add a new student
    new_student = {
        "F_Name": "Scott",
        "L_Name": "Young",
        "Student_ID": 78901,
        "Email": "scott.young@example.com"
    }

    students.append(new_student)

    print("\n--- UPDATED STUDENT LIST ---")
    print_students(students)

    # Save the updated list to the JSON file
    with open("student.json", "w") as file:
        json.dump(students, file, indent=4)

    print("\nThe student.json file has been updated successfully.")


if __name__ == "__main__":
    main()
