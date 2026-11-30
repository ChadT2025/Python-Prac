import sqlite3

from date import valid_date

def show_all():
    conn = sqlite3.connect('exspenses.db') 
    curr = conn.cursor()

    curr.execute("SELECT ID, * FROM exspenses")

    items = curr.fetchall()

    for item in items:
        print(f'ID: {item[1]}  {item[2]}    {item[3]}    R {item[4]}    Date: {item[5]}')

    conn.commit()
    conn.close()
    return items

def total_amout():
    conn = sqlite3.connect('exspenses.db') 
    curr = conn.cursor()

    curr.execute("SELECT SUM(amount) FROM exspenses")

    total = curr.fetchone()[0]
    print(total)

    conn.commit()
    conn.close()
    return total


def add_one(description, category, amount, date):
    if not valid_date(date):
        return False

    conn = sqlite3.connect('exspenses.db') 
    curr = conn.cursor()

    curr.execute("INSERT INTO exspenses (description, category, amount, date) Values(?,?,?,?)", (description, category, amount, date))

    conn.commit()
    conn.close()
    