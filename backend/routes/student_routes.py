from flask import Blueprint, jsonify, request

from models import db, Student

student_bp = Blueprint("student_bp", __name__)

@student_bp.route("/students", methods=["GET"])
def get_students():

    students = Student.query.all()

    result = []

    for student in students:
        result.append({
            "id": student.id,
            "name": student.name,
            "email": student.email,
            "course": student.course
        })

    return jsonify(result)

@student_bp.route("/students", methods=["POST"])
def add_student():

    data = request.json

    student = Student(
        name=data["name"],
        email=data["email"],
        course=data["course"]
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({"message":"Student Added"})