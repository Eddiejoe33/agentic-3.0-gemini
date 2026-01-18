import requests
from time import sleep

# 🔑 Telegram bot config
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# 🌍 Remotive API URL
API_URL = "https://remotive.io/api/remote-jobs?search=python"

print("🔍 Fetching jobs from Remotive API...")

res = requests.get(API_URL)
data = res.json()

jobs = data.get("jobs", [])

posted = 0

for job in jobs[:5]:  # limit to 5 jobs at a time
    title = job.get("title")
    company = job.get("company_name")
    location = job.get("candidate_required_location")
    url = job.get("url")

    if not title or not company or not url:
        continue

    message = f"""
🚨 NEW REMOTE JOB 🚨

💼 Role: {title}
🏢 Company: {company}
🌍 Location: {location}

🔗 Apply here:
{url}
"""

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    r = requests.post(TG_URL, data=payload).json()

    if r.get("ok"):
        print(f"✅ Posted: {title}")
        posted += 1
    else:
        print("❌ Failed:", r)

    sleep(4)  # Telegram flood limit

print(f"\n🎉 Done! Total jobs posted: {posted}")
