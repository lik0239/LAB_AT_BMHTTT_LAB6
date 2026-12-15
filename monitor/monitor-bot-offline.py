import time
import psutil

for i in range(1, 4):
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    text = f"Lab 6 | Sample {i}\nCPU: {cpu}%\nRAM: {ram}%"
    print(f"Local: Sample {i} | CPU={cpu}% | RAM={ram}%", flush=True)
    if i < 3:
        time.sleep(60)
