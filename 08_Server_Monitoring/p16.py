errors = []
with open("app.log","r") as file:
    for line in file:
        if "ERROR" in line:
            errors.append(line)

with open("error_report.txt","a") as file:
    file.write("===Error Report===")
    for error in errors:
        file.write(error+"\n")
        