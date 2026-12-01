import os 

print(os.getcwd())

os.chdir("08_Server_Monitoring")

print(os.getcwd())

if os.path.exists("PythonAutomation"):
    print("Directory Exists")
else:
    os.mkdir("PythonAutomation")

print(os.listdir())