
import os
from flask import Flask, render_template, request, redirect, url_for
import database

app = Flask(__name__)

# Create database table
database.create_table()


# Home page - Display all students
@app.route("/")
def home():
    conn = database.connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template("index.html", students=students)


# Add new student
@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    course = request.form.get("course", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not age or not course or not email:
        return "All fields are required!", 400

    try:
        age = int(age)

        if age <= 0:
            return "Age must be greater than zero!", 400

        conn = database.connect_db()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO students (name, age, course, email)
            VALUES (?, ?, ?, ?)
            """,
            (name, age, course, email)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    except ValueError:
        return "Please enter a valid age!", 400

    except Exception:
        return "Unable to add student. Check whether the email already exists.", 400


# Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    conn = database.connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# Run application
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
