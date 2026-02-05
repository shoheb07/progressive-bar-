import time
import sys

tasks = ["Initializing", "Loading Data", "Processing", "Finalizing"]

for i, task in enumerate(tasks, start=1):
    sys.stdout.write(f"\r{task}...")
    sys.stdout.flush()
    time.sleep(1)
    print(" Done")

print("All tasks completed.")