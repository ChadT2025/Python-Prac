from flask import Flask, request, jsonify

from func import(
    show_all,
    add_one,
    update_mark
)

app = Flask(__name__)

@app.route("/api/students", methods = ["GET"])
def show_all_marks():
    students = show_all()
    return jsonify({"students": students}),200


@app.route("/api/students", methods = ["POST"])
def add_one_mark():
    data = request.get_json()

    required = ('name', 'surname', 'mark')

    if not data or not all(field in data for field in required):
        return jsonify({'error': 'All fields are required to be filled in.'}), 400

    add_one(data['name'], data['surname'], data['mark'])

    return jsonify({
        'message': 'Student added succsessfully',
        'student': data
    }), 200


@app.route("/api/students/<int:id>", methods = ["PUT"])
def update_one_mark(id):
    data = request.get_json()

    if not data or "mark" not in data:
        return jsonify({'error': 'mark feild is required'}), 400

    updated = update_mark(data['mark'], id)
    if not updated:
        return jsonify({'error': 'Student not found'}),404

    return jsonify({
        'message': 'mark added succsessfully!',
        "id": id,
        "mark": data['mark']
    }), 200

if __name__ == '__main__':
    app.run(debug=True)