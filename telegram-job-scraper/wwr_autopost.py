import requests
from bs4 import BeautifulSoup
from time import sleep

# ---------------- BOT CONFIG ----------------
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# ---------------- WWR URL ----------------
WWR_URL = "https://weworkremotely.com/remote-jobs/search?term=python"

print("🔍 Fetching jobs from WeWorkRemotely...")

try:
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(WWR_URL, headers=headers, timeout=10)
    res.raise_for_status()
except requests.exceptions.RequestException as e:
    print("❌ Network error:", e)
    exit()

soup = BeautifulSoup(res.text, "html.parser")

# Jobs are inside <section class="jobs"> and <li class="feature"> or <li>
jobs_section = soup.find("section", class_="jobs")
if not jobs_section:
    print("❌ Could not find jobs section")
    exit()

job_list_items = jobs_section.find_all("li", class_=lambda x: x != "view-all")  # skip view-all

posted = 0
MAX_POSTS = 5

for job in job_list_items[:MAX_POSTS]:
    anchor = job.find("a", href=True)
    if not anchor:
        continue

    job_link = "https://weworkremotely.com" + anchor["href"]
    company = job.find("span", class_="company")
    title = job.find("span", class_="title")
    location = job.find("span", class_="region")

    company_text = company.text.strip() if company else "Unknown"
    title_text = title.text.strip() if title else "No Title"
    location_text = location.text.strip() if location else "Remote"

    message = f"""
🚨 NEW REMOTE JOB 🚨

💼 Role: {title_text}
🏢 Company: {company_text}
🌍 Location: {location_text}

🔗 Apply here:
{job_link}
"""

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:
        r = requests.post(TG_URL, data=payload, timeout=10).json()
    except Exception as e:
        print("❌ Failed to send message:", e)
        continue

    if r.get("ok"):
        print(f"✅ Posted: {title_text}")
        posted += 1
    else:
        print("❌ Failed:", r)

    sleep(4)  # Telegram flood limit

print(f"\n🎉 Done! Total jobs posted: {posted}")
