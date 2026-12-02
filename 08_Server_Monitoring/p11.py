import psutil 
processes = []
for p in psutil.process_iter(['pid','name']):
    memory = p.memory_info().rss / (1024*1024)
    processes.append({
        'PID':p.info['pid'],
        'Process':p.info['name'],
        "Memory(MB)":round(memory,2)
    })
for item in processes:
    if item["Memory(MB)"]>50:
        print(item)