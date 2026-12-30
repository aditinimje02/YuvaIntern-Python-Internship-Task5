
import csv
from database import connect_db


def export_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    with open("students_export.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Name", "Age", "Course", "Email"])
        writer.writerows(students)

    conn.close()

    print("Student records exported successfully!")
    print("File created: students_export.csv")


if __name__ == "__main__":
    export_students()
