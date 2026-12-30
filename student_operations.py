
from database import connect_db


def add_student(name, age, course, email):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
            (name, age, course, email)
        )
        conn.commit()
        print("Student added successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    if not students:
        print("No student records found.")
    else:
        for student in students:
            print(student)


def search_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?", (student_id,)
    )
    student = cursor.fetchone()

    conn.close()

    if student:
        print("Student found:", student)
    else:
        print("Student not found.")


def update_student(student_id, name, age, course, email):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?, email = ?
        WHERE id = ?
    """, (name, age, course, email, student_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found.")

    conn.close()


def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?", (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

    conn.close()
