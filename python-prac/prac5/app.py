from flask import Flask, request, jsonify

from func import (
    show_all,
    add_one,
    update_one,
    delete_one
)

app = Flask(__name__)

@app.route("/api/tasks", methods = ["GET"])
def show_all_tasks():
    tasks = show_all()
    return jsonify({'tasks': tasks}),200

@app.route("/api/tasks", methods = ["POST"])
def add_one_task():
    data = request.get_json()

    required = ('description', 'priority', 'date')

    if not data or not all(field in data for field in required):
        return jsonify({'error': 'all fields need to be filled in.'}),400

    add_one(data['description'], data['priority'], data['date'])

    return jsonify({
        'message': 'Task added!',
        'task': data
    }),201


@app.route("/api/tasks/<int:id>", methods = ["PUT"])
def update_one_task(id):
    data = request.get_json()

    if not data or not 'status' in data:
        return jsonify({'error': 'status field required'}),400

    updated = update_one(id)

    if not updated:
        return jsonify({'error': 'task does not exsist'}), 404

    return jsonify({
        'message': 'task updated',
        'id': id
    }),201

@app.route("/api/tasks/<int:id>", methods = ["DELETE"])
def delete_one_task(id):
    deleted = delete_one(id)

    if not deleted:
        return jsonify({'error': 'Task does not exsist'}), 404

    return jsonify({
        'message': 'Task deleted!',
        "id": id
    })
    

if __name__ == '__main__':
    app.run(debug=True)