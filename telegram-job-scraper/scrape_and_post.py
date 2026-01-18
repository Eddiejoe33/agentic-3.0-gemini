import requests
from bs4 import BeautifulSoup
from time import sleep

BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"

TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

SCRAPE_URL = "https://weworkremotely.com/remote-jobs/search?term=python"

headers = {
    "User-Agent": "Mozilla/5.0"
}

print("🔍 Scraping jobs...")

res = requests.get(SCRAPE_URL, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

jobs = soup.select("section.jobs article")

posted = 0

for job in jobs[:5]:
    title = job.select_one("span.title")
    company = job.select_one("span.company")
    link = job.find("a")

    if not title or not company or not link:
        continue

    job_link = "https://weworkremotely.com" + link["href"]

    message = f"""
🚨 NEW REMOTE JOB 🚨

💼 Role: {title.text.strip()}
🏢 Company: {company.text.strip()}
🌍 Location: Remote

🔗 Apply here:
{job_link}
"""

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    r = requests.post(TG_URL, data=payload).json()

    if r.get("ok"):
        print(f"✅ Posted: {title.text.strip()}")
        posted += 1
    else:
        print("❌ Failed:", r)

    sleep(4)

print(f"\n🎉 Done! Total jobs posted: {posted}")
