import psutil
import time
from datetime import datetime
CPU_THRESHOLD = 80   
RAM_THRESHOLD = 80   
LOG_FILE = "system_log.txt"

def get_system_usage():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return cpu, ram

def log_data(cpu, ram):
    with open(LOG_FILE, "a") as file:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{now} | CPU: {cpu}% | RAM: {ram}%\n")

def check_alert(cpu, ram):
    if cpu > CPU_THRESHOLD:
        print(f"⚠️ ALERT: High CPU Usage: {cpu}%")
    if ram > RAM_THRESHOLD:
        print(f"⚠️ ALERT: High RAM Usage: {ram}%")

def display(cpu, ram):
    print("="*40)
    print(f"CPU Usage : {cpu}%")
    print(f"RAM Usage : {ram}%")
    print("="*40)

def monitor_system():
    print("🖥️ System Monitor Started...\n")
    while True:
        cpu, ram = get_system_usage()
        display(cpu, ram)
        log_data(cpu, ram)
        check_alert(cpu, ram)
        time.sleep(3)

if __name__ == "__main__":
    monitor_system()
