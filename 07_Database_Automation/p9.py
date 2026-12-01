import sqlite3
import pandas as pd 
conn = sqlite3.connect("mydb.db")
data = {
    "name":["Chastity","Nick"],
    "age":[23,25]
}
df = pd.DataFrame(data)
df.to_sql("students",conn,if_exists="append",index=False)
print(df)
conn.close()