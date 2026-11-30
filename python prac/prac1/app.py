from flask import Flask, jsonify, request

from func import (
   add_one,
   show_all,
   complete
)

app = Flask(__name__)

@app.route("/api/appointments", methods = ["GET"])
def show_all_appointment():
    appointments = show_all()
    return jsonify({'appointments': appointments}),200
    


@app.route("/api/appointments", methods = ["POST"])
def add_one_appointment():
    data = request.get_json()

    required = ("name", "surname", "description", "date")

    if not data or not all(field in data for field in required):
        return jsonify({'error': 'all fields need to be completed'}), 400

    add_one(data['name'], data['surname'], data['description'], data['date'])

    return jsonify({
        'message': 'Appointment added succsessfully',
        'appointment': data['appointments']
    }),201
    
    
@app.route("/api/appointments/<int:id>", methods = ["PUT"])
def update_appointment(id):
    data = request.get_json()

    if not data or 'status' not in data:
        return jsonify({'error': 'Status is required'})

    updated = complete(id)
    if not updated:
        return jsonify({'error': 'appointment does not exist'})

    return jsonify({
        'message': 'appointment updated',
        'ID':id,
        'status': data['status']
    }),201

if __name__ == "__main__":
    app.run(debug=True)