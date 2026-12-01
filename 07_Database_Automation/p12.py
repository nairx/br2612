import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)
cursor = conn.cursor() 
cursor.execute("CREATE DATABASE broadridge3")
conn.commit()
conn.close()