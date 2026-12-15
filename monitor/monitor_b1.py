import psutil

cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory().percent
print(f"CPU: {cpu}% | RAM: {ram}%")
