import psutil
import time
processes = list(psutil.process_iter(['pid', 'name']))
#The additional loop at the beginning is used to initialize the CPU measurement counter for each process
for p in processes:
  try:
    p.cpu_percent()
  except (psutil.NoSuchProcess, psutil.AccessDenied):
    pass
time.sleep(1)
process_data = []
for p in processes:
  try:
    cpu = p.cpu_percent()
    process_data.append({
      "PID": p.pid,
      "Name": p.name(),
      "CPU": cpu
    })
  except (psutil.NoSuchProcess, psutil.AccessDenied):
    pass
print("\nTOP CPU CONSUMING PROCESSES")
for p in process_data:
  if p['CPU'] > 10:
    print(p)
