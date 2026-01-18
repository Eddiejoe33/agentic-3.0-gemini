import requests
import os
import schedule
import time

# ---------- Telegram Bot Config ----------
TOKEN = "8593388408:AAEJonziI5h-TYpfkaDeAkN0mcEVdq5tv7E"   # Replace with your bot token
CHANNEL = "@RemoteJobsAlertsHQ"       # Replace with your channel username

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


# ---------- Job List (Replace with Real Scraping Later) ----------
jobs = [
    {"title": "Python Developer", "link": "https://example.com/job1"},
    {"title": "Frontend Engineer", "link": "https://example.com/job2"}
]

# ---------- Posting Function ----------
def post_jobs():
    print("Posting jobs now...")
    for job in jobs:
        if not already_posted(job["link"]):
            message = f"💼 *{job['title']}*\nApply here: {job['link']}"
            result = send_message(message)
            print(result)
            mark_as_posted(job["link"])
        else:
            print(f"Already posted: {job['title']}")

# ---------- Send Immediate Test Message ----------
print("Sending immediate test post now...")
test_result = send_message("🚀 Test message: Telegram job bot is fully working!")
print(test_result)

# ---------- Schedule Jobs ----------
schedule.every().day.at("09:00").do(post_jobs)  # 9 AM
schedule.every().day.at("17:00").do(post_jobs)  # 5 PM

# ---------- Keep Script Running ----------
print("Bot is running and will post at 09:00 and 17:00 daily...")
while True:
    schedule.run_pending()
    time.sleep(30)
