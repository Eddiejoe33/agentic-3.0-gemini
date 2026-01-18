import requests
import csv
import os
import json
from time import sleep

CSV_FILE = "jobs.csv"
POSTED_FILE = "posted_jobs.json"
MAX_NEW = 10  # max new jobs to fetch per run

# ---------------- LOAD EXISTING CSV ----------------
existing_jobs = set()
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            existing_jobs.add(row['link'])

# ---------------- FETCH REMOTIVE API ----------------
API_URL = "https://remotive.io/api/remote-jobs?category=software-dev"

print("🔍 Fetching jobs from Remotive API...")
try:
    res = requests.get(API_URL, timeout=10)
    res.raise_for_status()
    data = res.json()
except Exception as e:
    print("❌ Failed to fetch Remotive jobs:", e)
    exit()

jobs = data.get("jobs", [])
if not jobs:
    print("❌ No jobs found")
    exit()

# ---------------- ADD NEW JOBS TO CSV ----------------
new_jobs = 0
fieldnames = ['title', 'company', 'location', 'link']

with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    # Write header if CSV is empty
    if os.stat(CSV_FILE).st_size == 0:
        writer.writeheader()

    for job in jobs:
        if new_jobs >= MAX_NEW:
            break
        link = job.get('url')
        if link in existing_jobs:
            continue

        writer.writerow({
            'title': job.get('title', 'No Title'),
            'company': job.get('company_name', 'Unknown'),
            'location': job.get('candidate_required_location', 'Remote'),
            'link': link
        })
        existing_jobs.add(link)
        new_jobs += 1
        print(f"✅ Added: {job.get('title')} at {job.get('company_name')}")
        sleep(0.5)

print(f"\n🎉 Done! Total new jobs added: {new_jobs}")
