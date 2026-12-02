import psutil 

memory = psutil.virtual_memory() 

print(f"Total Memory: {round(memory.total / (1024 ** 3))} GB")

print(f"Used Memory: {round(memory.used / (1024 ** 3))} GB")

print(f"Available Memory: {round(memory.available / (1024 ** 3))} GB")

print(f"Memory Usage: {memory.percent}%")

if memory.percent > 80:
    print("Warning: High Memory Usage")