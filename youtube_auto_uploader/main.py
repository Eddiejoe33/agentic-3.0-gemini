import time

print("=== YouTube Automation Demo Started ===\n")

videos = [
    "Day 1 – Motivation Video",
    "Day 2 – Fitness Video",
    "Day 3 – Discipline Video"
]

for video in videos:
    print(f"[INFO] Processing: {video}")
    time.sleep(1)
    print(f"[SUCCESS] Uploaded: {video}\n")
    time.sleep(1)

print("=== Automation Completed Successfully ===")
