import datetime
import time
import subprocess

# Set target time (24-hour format)
target_time = datetime.time(13, 59)  # 3:30 PM

while True:
    now = datetime.datetime.now().time()
    
    # Check if current time matches target time (within 1 minute)
    if now.hour == target_time.hour and now.minute == target_time.minute:
        print("Opening program...")
        
        # Example for Windows: open Notepad
        subprocess.Popen(["notepad.exe"])
        
        # Wait a minute to avoid reopening multiple times
        time.sleep(60)
    
    # Wait a bit before checking again
    time.sleep(10)