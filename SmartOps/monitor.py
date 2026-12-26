
import psutil
import platform

def get_system_metrics():

    # CPU Usage
    cpu = psutil.cpu_percent(interval=1)

    # RAM Usage
    ram = psutil.virtual_memory().percent

    # Disk Usage
    if platform.system() == "Windows":
        disk = psutil.disk_usage("C:/").percent
    else:
        disk = psutil.disk_usage("/").percent

    # Network Usage
    network = psutil.net_io_counters()

    sent = network.bytes_sent / (1024 * 1024)
    received = network.bytes_recv / (1024 * 1024)

    return {
        "CPU Usage": cpu,
        "RAM Usage": ram,
        "Disk Usage": disk,
        "Network Sent": round(sent, 2),
        "Network Received": round(received, 2)
    }

