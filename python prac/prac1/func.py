import sqlite3
from date import validate_date

def show_all():
    conn = sqlite3.connect('appointments.db')
    curr = conn.cursor()

    curr.execute("SELECT * FROM appointments")

    items = curr.fetchall()

    for item in items:
        print(item[1], item[2], item[3], item[4], item[5])

    conn.commit()
    conn.close()
    return items

def add_one(name,surname,desscription,date):
    if not validate_date(date):
        return False
    
    conn = sqlite3.connect('appointments.db')
    curr = conn.cursor()

    curr.execute("INSERT INTO appointments (first_name, last_name, description, date) VALUES (?,?,?,?)",(name,surname,desscription,date))

    conn.commit()
    conn.close()

def complete(appointment_id):
    conn = sqlite3.connect('appointments.db')
    curr = conn.cursor()

    curr.execute("UPDATE appointments SET status = 'Complete' WHERE id = ?", (appointment_id,))

    changed = curr.rowcount > 0

    conn.commit()
    conn.close()
    return changed
    
# add_one("Caylem", "Lennox", "Shots", "2026-11-12")
# show_all()