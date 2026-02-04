# Server Monitor (Python)

A simple configuration-driven Python script that monitors Linux disk usage and logs alerts.

## Files
- config.json: settings (threshold, environment, log file)
- monitor.py: monitoring script
- monitor.log: generated log output

## Run
python3 monitor.py

## Automate (cron every 5 minutes)
crontab -e
*/5 * * * * cd /path/to/server-monitor && /usr/bin/python3 monitor.py
