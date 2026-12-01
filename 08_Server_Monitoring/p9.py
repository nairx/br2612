import psutil
import time

for process in psutil.process_iter(["pid","name","status"]):
    p = psutil.Process(process.info['pid'])
    cpu = p.cpu_percent(interval=1)
    print("Process:",p.name())
    print(f"CPU Usage:{cpu}%")
    time.sleep(2)