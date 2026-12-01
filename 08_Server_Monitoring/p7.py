import psutil 

# app_name = "chrome.exe"
app_name = "StudentManagementV3.exe"

for process in psutil.process_iter(["name"]):
    if process.info['name'] == app_name:
        print(f"{app_name} is running")
        break
else:
    print(f"{app_name} is not running")