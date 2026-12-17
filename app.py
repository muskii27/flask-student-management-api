
from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "database.db"


# Connect to database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# HOME
@app.route("/")
def home():
    return jsonify({
        "message": "Student Management API",
        "status": "success"
    })


# GET: Show all students
@app.route("/students", methods=["GET"])
def get_students():
    connection = get_db_connection()

    students = connection.execute(
        "SELECT * FROM students"
    ).fetchall()

    connection.close()

    return jsonify([dict(student) for student in students])


# POST: Add a student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data or not all(key in data for key in ("id", "name", "marks")):
        return jsonify({"message": "id, name and marks are required"}), 400

    connection = get_db_connection()

    try:
        connection.execute(
            "INSERT INTO students (id, name, marks) VALUES (?, ?, ?)",
            (data["id"], data["name"], data["marks"])
        )
        connection.commit()

        return jsonify({
            "message": "Student added successfully"
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({"message": "Student ID already exists"}), 409

    finally:
        connection.close()


# PUT: Update a student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    if not data:
        return jsonify({"message": "Update data required"}), 400

    connection = get_db_connection()

    student = connection.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if student is None:
        connection.close()
        return jsonify({"message": "Student not found"}), 404

    name = data.get("name", student["name"])
    marks = data.get("marks", student["marks"])

    connection.execute(
        "UPDATE students SET name = ?, marks = ? WHERE id = ?",
        (name, marks, student_id)
    )

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Student updated successfully"
    })


# DELETE: Remove a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    connection = get_db_connection()

    cursor = connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"message": "Student not found"}), 404

    return jsonify({
        "message": "Student deleted successfully"
    })


if __name__ == "__main__":
    app.run(debug=True)
