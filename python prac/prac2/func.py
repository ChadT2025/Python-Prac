import sqlite3

def show_all():
    conn = sqlite3.connect('students.db')
    curr = conn.cursor()

    curr.execute("SELECT id, * FROM students")

    items = curr.fetchall()

    for item in items:
        print(f"{item[1]}  {item[2]} {item[3]}  Mark: {item[4]}%")


    conn.commit()
    conn.close()
    return items


def add_one(name, surname, mark):
    conn = sqlite3.connect('students.db')
    curr = conn.cursor()

    curr.execute("INSERT INTO students (first_name, last_name, mark) VALUES (?, ?, ?)", (name, surname, mark))

    conn.commit()
    conn.close()


def update_mark(mark, id):
    conn = sqlite3.connect('students.db')
    curr = conn.cursor()

    curr.execute("UPDATE students SET mark = (?) WHERE rowid = (?)", (mark, id,))

    changed = curr.rowcount > 0

    conn.commit()
    conn.close()
    return changed


update_mark(80, '4')
show_all()
