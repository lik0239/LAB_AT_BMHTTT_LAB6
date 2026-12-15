import logging
from pathlib import Path
import time
import psutil

LOG = Path(__file__).resolve().parent / "system_monitor.log"
logging.basicConfig(
    filename=LOG,
    filemode="w",
    level=logging.INFO,
    format="%(asctime)s | %(message)s",
    encoding="utf-8",
)


def collect_sample(index):
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage(str(Path(__file__).resolve().anchor)).percent
    net = psutil.net_io_counters()
    header = (
        f"Sample {index}: CPU={cpu}% | Memory={ram}% | Disk={disk}% | "
        f"Net(sent={net.bytes_sent}, recv={net.bytes_recv})"
    )
    logging.info(header)
    print(header, flush=True)

    procs = []
    for proc in psutil.process_iter(["pid", "name"]):
        procs.append(f"PID={proc.info['pid']} Name={proc.info['name']}")
        if len(procs) == 5:
            break
    logging.info("Processes: " + "; ".join(procs))


def main():
    for i in range(1, 4):
        collect_sample(i)
        if i < 3:
            time.sleep(10)
    print(f"Saved: {LOG.name}")


if __name__ == "__main__":
    main()
