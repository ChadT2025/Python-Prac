import sqlite3

conn = sqlite3.connect('appointments.db')
curr = conn.cursor()

curr.execute("""CREATE TABLE IF NOT EXISTS appointments(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        description TEXT,
        date TEXT,
        status TEXT DEFAULT 'Incomplete'
        )
""")

appointments = [
    ("Chad", "Teixeira", "Check UP", "2026-11-26"),
    ("Troye", "Whittal", "Vacination", "2026-11-30")
]

curr.executemany("INSERT INTO appointments (first_name, last_name, description, date) VALUES (?,?,?,?)", appointments)

conn.commit()
conn.close()