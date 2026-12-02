import psutil 
import shutil 
import subprocess
print("==== Server Health Report ====")
cpu = psutil.cpu_percent(interval=1)
print(f"CPU Usage:{cpu}%")
memory=psutil.virtual_memory()
print(f"Memory Usage:{memory.percent}%")
disk = shutil.disk_usage("C:\\")
disk_usage = round(disk.used/disk.total * 100)
print(f"Disk Usage:{disk_usage}%")
result = subprocess.run(["ping","-n","2","google.com"],capture_output=True,text=True)
if result.returncode == 0:
    print("Network Connected")
else:
    print("Network Not Reachable")
if cpu > 80 or memory.percent > 80 or disk_usage > 80:
    print("Server Status: Warning")
else:
    print("Server Status: Healthy")