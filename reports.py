
from database import connect_db


def generate_report():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()[0]

    print("\n===== STUDENT REPORT =====")
    print("Total Students:", total)

    cursor.execute("""
        SELECT course, COUNT(*)
        FROM students
        GROUP BY course
    """)

    records = cursor.fetchall()

    print("\nCourse-wise Student Count:")

    if records:
        for course, count in records:
            print(f"{course}: {count}")
    else:
        print("No records available.")

    conn.close()


if __name__ == "__main__":
    generate_report()
