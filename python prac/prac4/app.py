from flask import Flask, request, jsonify

from date import valid_date

from func import (
    add_one,
    show_all,
    total_amout
)

app = Flask(__name__)

@app.route("/api/exspenses", methods = ["GET"])
def show_all_exspenses():
    exspenses = show_all()
    return jsonify({'exspenses': exspenses}), 200

@app.route("/api/exspenses/total", methods = ["GET"])
def show_total():
    exspenses = total_amout()
    return jsonify({'exspenses': exspenses}), 200

@app.route("/api/exspenses", methods = ["POST"])
def add_to_exspenses():
    data = request.get_json()

    required = ('description', 'category', 'amount', 'date')

    if not data or not all(field in data for field in required):
        return jsonify({'error': 'all fields are required to be completed'}), 400

    if not valid_date(data['date']):
        return jsonify({'error': 'Invalid date use YYYY-DD-MM format'}), 400

    add_one(data['description'], data['category'], data['amount'], data['date'])

    return jsonify({
        'message': "exspense added",
        'exspenses': data
    }), 201

if __name__ == '__main__':
    app.run(debug=True)

