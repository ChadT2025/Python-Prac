import sqlite3

conn = sqlite3.connect('students.db')
curr = conn.cursor()

curr.execute("""CREATE TABLE IF NOT EXISTS students(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        mark INTEGER
        )
""")

students = [
    ('Chad', 'Teixeira', 80),
    ('Troye', 'Whittal', 85)
]

curr.executemany("INSERT INTO students (first_name, last_name, mark) VALUES(?,?,?)",students)

conn.commit()
conn.close()