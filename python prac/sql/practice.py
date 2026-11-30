import sqlite3

#establish connection with database
conn = sqlite3.connect("cusomer.db")

#create a cursor
curr = conn.cursor()



#Create a table
curr.execute("""CREATE TABLE IF NOT EXISTS customers (
       first_name text,
       last_name text,
       email text
     ) """)

#Inserting a single row into my table
#curr.execute("INSERT INTO customers VALUES ('Troye', 'Whittal', 'troye@gmail.com')")

#Inserting multiple rows into my table
#many_customers = [
   # ('Marco', 'Teixeira', 'marco@mweb.co.za'),
   # ('Tayla', 'Teixeira', 'tayla@gmail.com' ),
   # ('Christiaan', 'Nell', 'tiaan@gmail.com'),
#]

#curr.executemany("INSERT INTO customers VALUES (?,?,?)", many_customers)

#fetch and print data in our database
#curr.execute("SELECT * FROM customers")
#curr.fetchone()
#curr.fetchmany(3)
#print(curr.fetchall())

#format results
#curr.execute("SELECT * FROM customers")
#items = curr.fetchall()

#for item in items:
    #print(item[0] + " " + item[1] + "\t" + item[2])

#Row ids
#curr.execute("SELECT rowid, * FROM customers")
#items = curr.fetchall()
#for item in items:
 #   print(item)

#curr.execute("SELECT rowid, * FROM customers WHERE email = 'marco@mweb.co.za'")
#curr.execute("SELECT rowid, * FROM customers WHERE email LIKE '%.co.za'")
#items = curr.fetchall()
#for item in items:
#    print(item)

#update an item
#curr.execute(""" UPDATE customers SET first_name = "Tiaan"
 #               WHERE rowid = 6
  #  """)

#curr.execute("SELECT rowid, * FROM customers WHERE FIRST_NAME like '%iaan'")
#items = curr.fetchall()
#for item in items:
 #   print(item)

#deleting a row

#curr.execute("DELETE FROM customers WHERE rowid = 2")

#curr.execute("SELECT rowid, * FROM customers")
#items = curr.fetchall()
#for item in items:
 #   print(item)


#5 DATA TYPES
#NULL
#INTEGER
#REAL
#TEXT
#BLOB

#commit our command
conn.commit()

#Close your connection
conn.close()


