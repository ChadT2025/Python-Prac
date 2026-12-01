import sqlite3

from date import valid_date

from file import log_action

def show_all():
    conn = sqlite3.connect('bookings.db')
    curr = conn.cursor()

    curr.execute("SELECT ID, * FROM bookings ORDER BY service_date ASC")

    items = curr.fetchall()

    for item in items:
        print(f"ID: {item[1]} |  {item[2]} {item[3]}   {item[4]}  {item[5]}  {item[6]}   Date: {item[7]}")

    conn.commit()
    conn.close()
    return items

def show_one(booking_id):
    conn = sqlite3.connect('bookings.db')
    curr = conn.cursor()

    curr.execute("SELECT ID, * FROM bookings WHERE ID = ?", (booking_id,))

    items = curr.fetchall()

    for item in items:
        print(f"ID: {item[1]} |  {item[2]} {item[3]}   {item[4]}  {item[5]}  {item[6]}   Date: {item[7]}")
    

    conn.commit()
    conn.close()
    return items
    


def add_one(name,surname,registrarion, type, date):
    if not valid_date(date):
        return False

    conn = sqlite3.connect('bookings.db')
    curr = conn.cursor()

    curr.execute("INSERT INTO bookings (first_name, last_name, car_registration, service_type, service_date) VALUES (?,?,?,?,?)", (name,surname,registrarion,type,date))

    conn.commit()
    conn.close()
    log_action(f"{name}, {surname}, {registrarion}, {type}, {date} was added into bookings")



def update_one(booking_id):
    conn = sqlite3.connect('bookings.db')
    curr = conn.cursor()

    curr.execute("UPDATE bookings SET status = 'Complete' WHERE ID = ?", (booking_id,))

    changed = curr.rowcount > 0

    conn.commit()
    conn.close()
    if changed:
        log_action(f"{booking_id} was updated")
    return changed

def delete_one(booking_id):
    conn = sqlite3.connect('bookings.db')
    curr = conn.cursor()

    curr.execute("DELETE FROM bookings WHERE ID = ?", (booking_id,))

    changed = curr.rowcount > 0

    conn.commit()
    conn.close()
    if changed:
        log_action(f"booking id {booking_id} was deleted")
    return changed


