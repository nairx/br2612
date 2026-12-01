import sqlite3

conn = sqlite3.connect("mydb.db")

cursor = conn.cursor() 

sql = """
INSERT INTO students (name,age)
VALUES(?,?)
"""

# cursor.execute(sql,("John",21))
cursor.execute(sql,("Amy",23))

conn.commit()

conn.close()