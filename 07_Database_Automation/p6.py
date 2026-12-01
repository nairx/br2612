import sqlite3
conn = sqlite3.connect("mydb.db")
cursor = conn.cursor() 
data = [
    ("Mike",25),
    ("Cathy",27),
    ("Brian",21)
]
sql = """
INSERT INTO students (name,age)
VALUES(?,?)
"""
cursor.executemany(sql,data)
conn.commit()
conn.close()