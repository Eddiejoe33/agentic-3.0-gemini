import requests
from time import sleep

# ---------------- BOT CONFIG ----------------
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# ---------------- THE MUSE API ----------------
API_URL = "https://www.themuse.com/api/public/jobs?category=Software%20Engineering&level=Mid%20Level&location=Remote"

print("🔍 Fetching jobs from The Muse API...")

try:
    res = requests.get(API_URL, timeout=10)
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

jobs = data.get("results", [])
if not jobs:
    print("❌ No jobs found in API response")
    exit()

# ---------------- POST TO TELEGRAM ----------------
posted = 0
MAX_POSTS = 5  # limit per run

for job in jobs[:MAX_POSTS]:
    title = job.get("name")
    company = job.get("company", {}).get("name")
    locations = ", ".join([loc.get("name") for loc in job.get("locations", [])]) or "Remote"
    url = job.get("refs", {}).get("landing_page")

    if not title or not company or not url:
        continue

    message = f"""
🚨 NEW REMOTE JOB 🚨

💼 Role: {title}
🏢 Company: {company}
🌍 Location: {locations}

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
