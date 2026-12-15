from pathlib import Path
import time
import psutil

for i in range(1, 4):
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage(str(Path(__file__).resolve().anchor)).percent
    text = f"Lab 6 | Sample {i}\nCPU: {cpu}%\nRAM: {ram}%\nDisk: {disk}%"
    print(f"Local: Sample {i} | CPU={cpu}% | RAM={ram}% | Disk={disk}%", flush=True)
    if i < 3:
        time.sleep(60)
