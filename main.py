
from database import create_table
from student_operations import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)


def main():
    create_table()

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
            name = input("Enter student name: ")
            age = int(input("Enter age: "))
            course = input("Enter course: ")
            email = input("Enter email: ")

            add_student(name, age, course, email)

        elif choice == "2":
            view_students()

        elif choice == "3":
            student_id = int(input("Enter student ID: "))
            search_student(student_id)

        elif choice == "4":
            student_id = int(input("Enter student ID: "))
            name = input("Enter new name: ")
            age = int(input("Enter new age: "))
            course = input("Enter new course: ")
            email = input("Enter new email: ")

            update_student(student_id, name, age, course, email)

        elif choice == "5":
            student_id = int(input("Enter student ID: "))
            delete_student(student_id)

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

