
import schedule
import time
import subprocess

def run_pipeline():
    subprocess.run(["python","main.py"])

schedule.every().day.at("08:00").do(run_pipeline)

while True:
    schedule.run_pending()
    time.sleep(60)
