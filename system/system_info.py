import psutil
import platform

def get_system_info():
    info = {
        "CPU Usage": f"{psutil.cpu_percent()}%",
        "Memory Usage": f"{psutil.virtual_memory().percent}%",
        "Disk Usage": f"{psutil.disk_usage('/').percent}%",
        "System": platform.system(),
        "Machine": platform.machine(),
        "Uptime (seconds)": int(psutil.boot_time())
    }

    formatted = "\n".join([f"{k}: {v}" for k, v in info.items()])
    return formatted
