import os 

username = os.getenv("USERNAME")
print("Logged-in User:",username)


dburl = os.getenv("DB_URL")
print(dburl)