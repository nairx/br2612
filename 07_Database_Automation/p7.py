import sqlite3
conn = sqlite3.connect("mydb.db")
cursor = conn.cursor() 
cursor.execute("select * from students where id=3")
row = cursor.fetchone()
print(row)
print(row[0])
conn.close()