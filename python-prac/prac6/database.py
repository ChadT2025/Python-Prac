import sqlite3

conn= sqlite3.connect('bookings.db')
curr = conn.cursor()

curr.execute("""CREATE TABLE IF NOT EXISTS bookings (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        car_registration TEXT,
        service_type TEXT,
        service_date TEXT,
        status TEXT DEFAULT 'Pending')
""")

bookings = [
    ("Chad", "Teixeira", "XXXX-YYY-545", "Oil Service", "2026-10-11"),
    ("Troye", "Whittal", "YYYY-XXX-232", "Engine Service", "2026-05-10")
]

curr.executemany("INSERT INTO bookings (first_name, last_name, car_registration, service_type, service_date) VALUES (?,?,?,?,?)", bookings)

conn.commit()
conn.close()