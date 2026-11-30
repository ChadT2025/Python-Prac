from flask import Flask, jsonify, request

from practice import (
    show_all,
    add_one,
    delete_one,
    add_many,
    find_marks,
    update_mark
)

app = Flask(__name__)

@app.route("/api/students", methods = ["GET"])
def get_all_students():
    students = show_all()
    return jsonify({"students": students}), 200



@app.route("/api/students/marks/<int:mark>", methods = ["GET"])
def get_student_mark(mark):
    students = find_marks(mark)
    return jsonify({"students": students}), 200



@app.route("/api/students", methods = ["Post"])
def create_student():
    data = request.get_json()

    required = ("name", "surname", "email", "mark")

    if not data or not all(field in data for field in required):
        return jsonify({"error": "name, surname, email, and mark are required"}), 400

    add_one(data["name"], data["surname"], data["email"], data["mark"])

    return jsonify({
        "message": "Student added successsfully",
        "student": data
    }), 201

@app.route("/api/students/bulk", methods = ["POST"])
def create_many_students():
    data = request.get_json()

    if not isinstance(data, list):
        return jsonify({"error": "Expected a JSON list of students"}), 400

    records =[ (item["name"], item["surname"], item["email"], item["mark"])
    for item in data 
    ]
    add_many(records)
    return jsonify({
        "message": f"{len(records)} students added succsessfully!"
        }), 201


@app.route("/api/students/<int:id>", methods = ["PUT"])
def edit_student_mark(id):
    data = request.get_json()
    if not data or "mark" not in data:
        return jsonify({"error": "mark is required"}), 400

    updated = update_mark(data["mark"], id)
    if not updated:
        return jsonify({"error": "Couldnt find student id"}), 404

    return jsonify({
        "message": "Succsesfully changed mark",
        "id": id,
        "mark": data["mark"]
    }), 200

@app.route("/api/students/<int:id>", methods = ["DELETE"])
def delete_student(id):
    deleted = delete_one(id)

    if not deleted:
        return jsonify({"error": "cannot find student"}), 404

    return jsonify({
        "message": "Student deleted succsessfully",
        "id": id
    }), 200

if __name__ == "__main__":
    app.run(debug=True)