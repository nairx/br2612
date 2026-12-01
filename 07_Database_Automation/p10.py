import sqlite3
import pandas as pd 
conn = sqlite3.connect("mydb.db")
df = pd.read_csv("software_licenses.csv")
df.to_sql("softwarelicenses",conn,index=False)
conn.close()

