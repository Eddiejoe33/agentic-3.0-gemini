import requests
import os
import schedule
import time
from bs4 import BeautifulSoup

# ---------- Telegram Bot Config ----------
TOKEN = "8593388408:AAEJonziI5h-TYpfkaDeAkN0mcEVdq5tv7E"       # Replace with your bot token
CHANNEL = "@RemoteJobsAlertsHQ"      # Replace with your channel username

def send_message(text):
    """Send a message to Telegram channel."""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHANNEL, "text": text, "parse_mode": "Markdown"}
    response = requests.post(url, data=payload)
    return response.json()

# ---------- Job Storage ----------
POSTED_FILE = "posted_jobs.txt"
if not os.path.exists(POSTED_FILE):
    open(POSTED_FILE, "w").close()

def already_posted(job_link):
    with open(POSTED_FILE, "r") as f:
        return job_link in f.read().splitlines()

def mark_as_posted(job_link):
    with open(POSTED_FILE, "a") as f:
        f.write(job_link + "\n")

# ---------- Scrape RemoteOK Jobs ----------
def scrape_jobs():
    url = "https://remoteok.com/remote-dev-jobs"
    headers = {"User-Agent": "Mozilla/5.0"}
    jobs = []

    try:
        r = requests.get(url, headers=headers)
        soup = BeautifulSoup(r.text, "lxml")

        # Find all job rows
        for job_row in soup.find_all("tr", class_="job"):
            title_tag = job_row.find("h2", {"itemprop": "title"})
            link_tag = job_row.find("a", {"itemprop": "url"}, href=True)
            if title_tag and link_tag:
                job_link = "https://remoteok.com" + link_tag['href']
                jobs.append({"title": title_tag.text.strip(), "link": job_link})

    except Exception as e:
        print("Error scraping jobs:", e)

    return jobs

# ---------- Posting Function ----------
def post_jobs():
    print("Checking for new jobs...")
    jobs = scrape_jobs()
    if not jobs:
        print("No jobs found.")
        return

    for job in jobs:
        if not already_posted(job["link"]):
            message = f"💼 *{job['title']}*\nApply here: {job['link']}"
            result = send_message(message)
            print(result)
            mark_as_posted(job["link"])
        else:
            print(f"Already posted: {job['title']}")

# ---------- Immediate Test Post ----------
send_message("🚀 Telegram job bot is live and running!")

# ---------- Schedule Jobs ----------
schedule.every().day.at("09:00").do(post_jobs)  # 9 AM
schedule.every().day.at("20:00").do(post_jobs)  # 5 PM

print("Bot is running and will post at 09:00 and 17:00 daily...")

# ---------- Keep Script Running ----------
while True:
    schedule.run_pending()
    time.sleep(30)
