import sqlite3

conn = sqlite3.connect("mydb.db")

cursor = conn.cursor() 

sql = """
UPDATE students
SET age=?
WHERE name=?
"""

cursor.execute(sql,(27,"John"))

conn.commit()

conn.close()