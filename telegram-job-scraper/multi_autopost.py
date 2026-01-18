import csv
import requests
from time import sleep

BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

with open("jobs.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for job in reader:
        message = f"""
🚨 NEW REMOTE JOB 🚨

💼 Role: {job['title']}
🏢 Company: {job['company']}
🌍 Location: {job['location']}

🔗 Apply here:
{job['link']}
"""

        payload = {
            "chat_id": CHAT_ID,
            "text": message
        }

        response = requests.post(url, data=payload).json()

        if response.get("ok"):
            print(f"✅ Posted: {job['title']}")
        else:
            print("❌ Failed:", response)

        sleep(3)  # avoid Telegram flood limit
