
import json
import os

FILE_NAME = "students.json"

# Load students from file
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save students to file
def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


# 1. Add Student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    course = input("Enter course: ")

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    student = {
        "name": name,
        "roll": roll,
        "course": course
    }

    students.append(student)
    save_students()
    print("Student added successfully!")


# 2. View Students
def view_students():
    print("\n===== STUDENT DETAILS =====")

    if not students:
        print("No students found")
    else:
        for student in students:
            print("Name:", student["name"])
            print("Roll:", student["roll"])
            print("Course:", student["course"])
            print("--------------------")


# 3. Search Student
def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll:", student["roll"])
            print("Course:", student["course"])
            return

    print("Student not found")


# 4. Update Student
def update_student():
    roll = input("Enter roll number to update: ")

    for student in students:
        if student["roll"] == roll:
            student["name"] = input("Enter new name: ")
            student["course"] = input("Enter new course: ")

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found")


# 5. Delete Student
def delete_student():
    roll = input("Enter roll number to delete: ")

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found")


# Main Program
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
