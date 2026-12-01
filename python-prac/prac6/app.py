from flask import Flask,request,jsonify

from func import (
    add_one,
    show_one,
    show_all,
    delete_one,
    update_one
)

app = Flask(__name__)

@app.route("/api/bookings", methods = ["GET"])
def show_all_bookings():
    bookings = show_all()
    return jsonify({'bookings': bookings}),200


@app.route("/api/bookings/<int:id>", methods = ["GET"])
def show_one_bookings(id):
    bookings = show_one(id)
    return jsonify({'bookings': bookings}),200


@app.route("/api/bookings", methods = ["POST"])
def add_one_booking():
    data = request.get_json()

    required = ('name', 'surname', 'registration', 'type', 'date')

    if not data or not all(field in data for field in required):
        return jsonify({'error': 'All fields must be filled in'}),400

    add_one(data['name'], data['surname'], data['registration'], data['type'], data['date'])

    return jsonify({
        'message': 'Booking Added Succsesfully',
        "bookings": data
    }), 201



@app.route("/api/bookings/<int:id>", methods = ["PUT"])
def update_one_record(id):
    data = request.get_json()

    if not data or not 'status' in data:
        return jsonify({'error': 'Status is required'}), 400

    updated = update_one(id)

    if not updated:
        return jsonify({'error': 'booking does not exist'}), 404

    return jsonify({
        'message': 'booking status updated',
        'id': id
    }),201


@app.route("/api/bookings/<int:id>", methods = ["DELETE"])
def delete_one_record(id):
    deleted = delete_one(id)

    if not deleted:
        return jsonify({'error':'Booking does not exist'}),400

    return jsonify({
        'message': 'booking deleted',
        'id': id
    }),201


if __name__ == '__main__':
    app.run(debug=True)