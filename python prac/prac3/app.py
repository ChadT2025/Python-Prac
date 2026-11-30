from flask import Flask, request, jsonify

from func import (
    show_all,
    borrowed_books,
    add_one,
    update_date
)

app = Flask(__name__)

@app.route("/api/books", methods = ["GET"])
def show_all_loans():
    books = show_all()
    return jsonify({'books': books}), 200



@app.route("/api/books/borrowed", methods = ["GET"])
def Show_all_borrowed():
    books = borrowed_books()
    return jsonify({"books": books}), 200



@app.route("/api/books", methods = ["POST"])
def add_one_entry():
    data = request.get_json()

    required = ("name", "surname", "bookname", "bookdate")

    if not data or not all(field in data for field in required):
        return jsonify({'error': 'all fields need to be complete'}), 400

    add_one(data['name'], data['surname'], data['bookname'], data['bookdate'])

    return jsonify({
        'message': 'added succsessfully',
        'books': data
    }), 201



@app.route("/api/books/<int:id>", methods = ["PUT"])
def update_one_status(id):
    data = request.get_json()

    if not data or not 'status' in data:
        return jsonify({'error': 'status is required'}), 400

    updated= update_date(id)

    if not updated:
        return jsonify({'error': 'cannot find id'}), 404

    return jsonify({
        'message': 'status updated!',
        "ID": id
    }),201


if __name__ == '__main__':
    app.run(debug=True)