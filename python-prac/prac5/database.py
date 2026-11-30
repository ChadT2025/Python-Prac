import sqlite3

conn = sqlite3.connect('tasks.db')
curr = conn.cursor()

curr.execute("""CREATE TABLE IF NOT EXISTS tasks (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        task_description TEXT,
        priority TEXT,
        due_date TEXT,
        status TEXT DEFAULT 'Incomplete'
        )
""")

tasks = [
    ("Javascript Project", "High", "2026-05-17"),
    ("Python Project", "High", "2026-06-20"),
    ("Homework Task", "Low", "2026-08-07")
]

curr.executemany("INSERT INTO tasks (task_description,  priority,  due_date) VALUES (?,?,?)", tasks)

conn.commit()
conn.close()
