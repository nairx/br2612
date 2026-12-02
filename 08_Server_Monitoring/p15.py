eror_count = 0
with open("app.log","r") as file:
    for line in file:
        if "ERROR" in line:
            print(line)
            eror_count += 1

print(f"Total Errors:{eror_count}")