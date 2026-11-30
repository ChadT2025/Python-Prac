import sqlite3

from date import valid_date

from filehandle import log_action

def show_all():
    conn = sqlite3.connect('tasks.db')
    curr = conn.cursor()

    curr.execute("SELECT ID, * FROM tasks ORDER BY due_date ASC")
    items = curr.fetchall()

    for item in items:
        print(f"ID {item[1]}  {item[2]}   {item[3]}    {item[4]}    {item[5]}")


    conn.commit()
    conn.close()
    return items


def add_one(description, priority, date):
    if not valid_date(date):
        return False

    conn = sqlite3.connect('tasks.db')
    curr = conn.cursor()

    curr.execute("INSERT INTO tasks (task_description,  priority,  due_date) VALUES (?,?,?)", (description,priority,date))

    conn.commit()
    conn.close()
    log_action(f"Added {description}, {priority}, {date}")
    return True

def update_one(task_id):
    conn = sqlite3.connect('tasks.db')
    curr = conn.cursor()

    curr.execute("UPDATE tasks SET status = 'Complete' WHERE ID = ?", (task_id,))

    changed = curr.rowcount > 0

    conn.commit()
    conn.close()

    if changed:
        log_action(f"task{task_id} was upadted")    
    return changed


def delete_one(task_id):
    conn = sqlite3.connect('tasks.db')
    curr = conn.cursor()

    curr.execute("DELETE FROM tasks WHERE ID = ?", (task_id,))

    changed = curr.rowcount > 0

    conn.commit()
    conn.close()

    if changed:
        log_action(f"task at {task_id} was deleted")
    return changed

    