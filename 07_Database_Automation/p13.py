import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="broadridge3"
)
cursor = conn.cursor() 
cursor.execute("CREATE TABLE customers (name varchar(100),email varchar(150))")
conn.commit()
conn.close()