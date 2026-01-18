import csv
import json
import requests
import os
from time import sleep

# ---------------- CONFIG ----------------
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

CSV_FILE = "jobs.csv"
POSTED_FILE = "posted_jobs.json"
MAX_POSTS = 5  # max jobs per run

# ---------------- LOAD POSTED JOBS ----------------
if os.path.exists(POSTED_FILE):
    with open(POSTED_FILE, "r") as f:
        posted_jobs = json.load(f)
else:
    posted_jobs = []

# ---------------- READ CSV ----------------
jobs_to_post = []
with open(CSV_FILE, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        job_id = row['link']  # use URL as unique ID
        if job_id not in posted_jobs:
            jobs_to_post.append(row)

if not jobs_to_post:
    print("🎉 No new jobs to post.")
    exit()

# ---------------- POST TO TELEGRAM ----------------
posted_count = 0

for job in jobs_to_post[:MAX_POSTS]:
    title = job['title']
    company = job['company']
    location = job.get('location', 'Remote')
    url = job['link']

    message = f"💼 Role: {title}\n🏢 Company: {company}\n🌍 Location: {location}"

    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "reply_markup": json.dumps({
            "inline_keyboard": [[
                {"text": "Apply Now", "url": url}
            ]]
        })
    }

    try:
        res = requests.post(TG_URL, data=payload, timeout=10).json()
    except Exception as e:
        print("❌ Failed to send message:", e)
        continue

    if res.get("ok"):
        print(f"✅ Posted: {title} at {company}")
        posted_jobs.append(url)  # mark as posted
        posted_count += 1
    else:
        print("❌ Failed:", res)

    sleep(2)  # avoid Telegram flood

# ---------------- SAVE POSTED JOBS ----------------
with open(POSTED_FILE, "w") as f:
    json.dump(posted_jobs, f, indent=2)

print(f"\n🎉 Done! Total jobs posted: {posted_count}")
