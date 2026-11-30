import sqlite3

def show_all():
    conn = sqlite3.connect('books.db')
    curr = conn.cursor()

    curr.execute("SELECT ID, * FROM books")

    items = curr.fetchall()

    for item in items:
        print(f"{item[1]} | {item[2]} {item[3]}  {item[4]}  {item[5]}  {item[6]}")

    conn.commit()
    conn.close()
    return items

    
def add_one(name,surname,bookname,bookdate):
    conn = sqlite3.connect('books.db')
    curr = conn.cursor()

    curr.execute("INSERT INTO books (first_name, last_name, book_name, date_borrowed) VALUES (?, ?, ?, ?)", (name,surname,bookname,bookdate))

    conn.commit()
    conn.close()
    


def update_date(book_id):
    conn = sqlite3.connect('books.db')
    curr = conn.cursor()

    curr.execute("UPDATE books SET status = 'Returned' WHERE id = ?", (book_id,))

    conn.commit()
    conn.close()


def borrowed_books():
    conn = sqlite3.connect('books.db')
    curr = conn.cursor()

    curr.execute("SELECT ID, * FROM books WHERE status = 'not returned'")

    items = curr.fetchall()

    for item in items:
        print(f'{item[1]} | {item[2]} {item[3]}  {item[4]}  {item[5]} {item[6]}')


    conn.commit()
    conn.close()
    return items