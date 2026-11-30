import sqlite3

# curr.execute("""CREATE TABLE IF NOT EXISTS students (
#     first_name TEXT,
#     last_name TEXT,
#     email TEXT,
#     mark INTEGER
#     )
# """)

def show_all():
    conn = sqlite3.connect("student.db")
    curr = conn.cursor()

    curr.execute("SELECT rowid, * FROM students")
    items = curr.fetchall()
    for item in items:
        print(f"{item[0]}  {item[1]} {item[2]}  {item[3]}    {item[4]}%")

    conn.close()
    return items

def add_one(name,surname,email,mark):
    conn = sqlite3.connect("student.db")
    curr = conn.cursor()

    curr.execute("INSERT INTO students VALUES (?,?,?,?)", (name,surname,email,mark))

    conn.commit()
    conn.close()

def delete_one(id):
    conn = sqlite3.connect("student.db")
    curr = conn.cursor()

    curr.execute("DELETE FROM students WHERE rowid = ?",(id,))
    deleted = curr.rowcount > 0

    conn.commit()
    conn.close()
    return deleted

def add_many(list):
    conn = sqlite3.connect("student.db")
    curr = conn.cursor()

    curr.executemany("INSERT INTO students VALUES (?,?,?,?)" , (list))

    conn.commit()
    conn.close()
    
def find_marks(mark):
     conn = sqlite3.connect("student.db")
     curr = conn.cursor()

     curr.execute("SELECT * FROM students WHERE mark >= (?)", (mark,))
     items = curr.fetchall()

     for item in items:
         print(item)

     conn.commit()
     conn.close()
     return items

def update_mark(mark, id):
    conn = sqlite3.connect("student.db")
    curr = conn.cursor()

    curr.execute("UPDATE students SET mark = (?) WHERE rowid = (?)", (mark, id)),
    updated = curr.rowcount > 0

    conn.commit()
    conn.close()
    return updated
    

# students = [
#     ("Chad", "Teixeira", "chadtex08@gmail.com", 85),
#     ("Troye", "whittal", "troye@gmail.com", 90),
#     ("Christiaan", "Nell", "Tiaan@gmail.com", 75),
# ]

# curr.execute("INSERT INTO students VALUES (?,?,?,?)", students)


 