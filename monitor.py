import json
import shutil
import getpass
import subprocess
from datetime import datetime

# 1) Read config.json (Configuration-Driven)
with open("config.json", "r") as f:
    config = json.load(f)

threshold = config["disk_usage_warning_threshold"]
environment = config["environment"]
log_file = config["log_file"]
disk_path = config.get("disk_path", "/")

# 2) Collect system info (System Monitoring)
usage = shutil.disk_usage(disk_path)
disk_percent = (usage.used / usage.total) * 100

current_user = getpass.getuser()

# uptime (Linux command)
uptime_result = subprocess.getoutput("uptime")  # example: "up 2 hours, 3 minutes"

timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

# 3) Alert logic (Alert Logic)
status = "OK"
message = "Disk usage normal"

if disk_percent >= threshold:
    status = "WARNING"
    message = f"Disk usage high (threshold {threshold}%)"
    print("WARNING:", message)

# 4) Logging (Append logs to file)
log_line = (
    f"{timestamp} | {environment} | {status} | disk_usage={disk_percent:.2f}% "
    f"| user={current_user} | uptime={uptime_result}\n"
)

with open(log_file, "a") as f:
    f.write(log_line)

# Optional: print OK too (helpful when testing)
if status == "OK":
    print("OK:", f"Disk usage is {disk_percent:.2f}%")
