import sqlite3

conn = sqlite3.connect("mydb.db")

cursor = conn.cursor() 

cursor.execute("DELETE FROM students where name='John'")

conn.commit() 

conn.close()