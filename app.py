
from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul", "marks": 85},
    {"id": 2, "name": "Priya", "marks": 90}
]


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
    return jsonify(students)


# POST: Add a new student
@app.route("/students", methods=["POST"])
def add_student():
    new_student = request.get_json()

    if not new_student:
        return jsonify({"message": "Student data required"}), 400

    students.append(new_student)

    return jsonify({
        "message": "Student added successfully",
        "student": new_student
    }), 201


# PUT: Update student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    updated_data = request.get_json()

    if not updated_data:
        return jsonify({"message": "Update data required"}), 400

    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_data.get(
                "name", student["name"]
            )
            student["marks"] = updated_data.get(
                "marks", student["marks"]
            )

            return jsonify({
                "message": "Student updated successfully",
                "student": student
            })

    return jsonify({"message": "Student not found"}), 404


# DELETE: Remove student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return jsonify({
                "message": "Student deleted successfully"
            })

    return jsonify({"message": "Student not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
