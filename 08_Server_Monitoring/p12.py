import shutil 
disk = shutil.disk_usage("C:\\")
total = round(disk.total / (1024 ** 3))
used = round(disk.used / (1014 ** 3))
free = round(disk.free / (1024**3))
print(f"Total:{total} GB")
print(f"Used:{used} GB")
print(f"Free Space:{free} GB")
usage = round((used/total) * 100)
if usage > 80:
    print("Warning: Disk Space is running low")