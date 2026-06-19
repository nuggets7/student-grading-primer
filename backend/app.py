from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    try: 
        students = db.get_all_students()
        return jsonify(students), 200
    except Exception:
        return jsonify({"error":"Could not retrieve students"}), 404


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.json
    
    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")

    try:
        student = db.insert_student(name.strip(), course.strip(), mark)
        return jsonify(student), 200
    except Exception:
        return jsonify({"error": "Failed to add student"}), 404


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    student_data = request.json
    
    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")
    
    student_exists = db.get_student_by_id(student_id)
    if not student_exists:
        return jsonify({"error": "No such student id exists"}), 404

    try:
        student = db.update_student(student_id, name=name.strip(), course=course.strip(), mark=mark)
        return jsonify(student), 200
    except Exception:
        return jsonify({"error": "Failed to update student data"}), 404 


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    
    student_exists = db.get_student_by_id(student_id)
    if not student_exists:
        return jsonify({"error": "No such student id exists"}), 404
    
    try:
        result = db.delete_student(student_id)
        return jsonify(result), 200
    except Exception:
        return jsonify({"error": "Could not delete student"}), 404


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    
    try:
        students = db.get_all_students()
        
        if not students:
            return jsonify({"error": "There are no students in the database"}), 404
        
        marks = [student["mark"] for student in students]
        s_count = len(marks)
        s_average = (sum(marks) / len(marks))
        s_min = min(marks)
        s_max = max(marks)
        stats = {"count": s_count, "average": s_average, "min": s_min, "max": s_max}
        return jsonify(stats), 200
    except Exception:
        return jsonify({"error": "Failed to get student statistics"}), 404


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
