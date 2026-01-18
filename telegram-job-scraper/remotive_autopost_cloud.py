import cloudscraper
from time import sleep

# ---------------- BOT CONFIG ----------------
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# ---------------- REMOTIVE API ----------------
API_URL = "https://remotive.io/api/remote-jobs?search=python"

print("🔍 Fetching jobs from Remotive API via Cloudscraper...")

# Create a Cloudscraper session (bypasses Cloudflare)
scraper = cloudscraper.create_scraper()

try:
    res = scraper.get(API_URL, timeout=15)
except Exception as e:
    print("❌ Network or Cloudflare error:", e)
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
MAX_POSTS = 5  # limit per run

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
        r = scraper.post(TG_URL, data=payload, timeout=10).json()
    except Exception as e:
        print("❌ Failed to send message:", e)
        continue

    if r.get("ok"):
        print(f"✅ Posted: {title}")
        posted += 1
    else:
        print("❌ Failed:", r)

    sleep(4)  # Telegram flood limit

print(f"\n🎉 Done! Total jobs posted: {posted}")
