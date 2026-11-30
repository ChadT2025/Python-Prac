import sqlite3

conn = sqlite3.connect('exspenses.db')
curr = conn.cursor()

curr.execute("""CREATE TABLE IF NOT EXISTS exspenses (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT,
        category TEXT,
        amount INTEGER,
        date TEXT
        )
""")

money = [
    ('Rent', 'Home Exspenseses', 4000, '2026-30-11'),
    ('Food', 'Food Exspenses', 300, '2026-30-11')
]

curr.executemany("INSERT INTO exspenses (description, category, amount, date) VALUES (?, ?, ?, ?)", money)

conn.commit()
conn.close()
