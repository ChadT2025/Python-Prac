import sqlite3

conn = sqlite3.connect('books.db')

curr = conn.cursor()

curr.execute("""CREATE TABLE IF NOT EXISTS books(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        book_name TEXT,
        date_borrowed TEXT,
        status TEXT DEFAULT 'not returned'
        )
""")

books_list = [
    ('Chad', 'Teixeira', 'Hunger Games', '2026-05-17'),
    ('Troye', 'Whittal', 'Medical Reaserch', '2026-05-10')
]

curr.executemany("INSERT INTO books (first_name, last_name, book_name, date_borrowed) VALUES (?,?,?,?)", books_list)

conn.commit()
conn.close()