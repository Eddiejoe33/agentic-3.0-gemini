import requests
from time import sleep

# ---------------- BOT CONFIG ----------------
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# ---------------- REMOTIVE API ----------------
API_URL = "https://remotive.io/api/remote-jobs?search=python"
HEADERS = {"User-Agent": "Mozilla/5.0"}

print("🔍 Fetching jobs from Remotive API...")

# ---------------- GET JOBS ----------------
try:
    res = requests.get(API_URL, headers=HEADERS, timeout=10)
except requests.exceptions.RequestException as e:
    print("❌ Network error:", e)
    exit()

if res.status_code != 200:
    print(f"❌ API request failed with status {res.status_code}")
    print(res.text[:500])
    exit()

try:
    data = res.json()
except ValueError:
    print("❌ API did not return valid JSON")
    print(res.text[:500])
    exit()

jobs = data.get("jobs", [])
if not jobs:
    print("❌ No jobs found in API response")
    exit()

# ---------------- POST TO TELEGRAM ----------------
posted = 0
MAX_POSTS = 5  # Limit per run

for job in jobs[:MAX_POSTS]:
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

    try:
        r = requests.post(TG_URL, data=payload, timeout=10).json()
    except requests.exceptions.RequestException as e:
        print("❌ Failed to send message:", e)
        continue
    except ValueError:
        print("❌ Telegram did not return valid JSON")
        continue

    if r.get("ok"):
        print(f"✅ Posted: {title}")
        posted += 1
    else:
        print("❌ Failed:", r)

    sleep(4)  # Telegram flood limit

print(f"\n🎉 Done! Total jobs posted: {posted}")
