import psutil

for process in psutil.process_iter(["pid","name","status"]):
    print(process.info)