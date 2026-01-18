import requests
from datetime import datetime

# 🔑 YOUR BOT TOKEN
BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"

# 📢 YOUR CHANNEL USERNAME
CHAT_ID = "@RemoteJobsAlertsHQ"

# 📝 MESSAGE TO POST
message = f"""
🚨 NEW JOB ALERT 🚨

📌 Role: Python Developer
🏢 Company: Remote Tech
🌍 Location: Remote
💰 Salary: Competitive

⏰ Posted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Apply now!
"""

# 🚀 SEND MESSAGE
url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
payload = {
    "chat_id": CHAT_ID,
    "text": message
}

response = requests.post(url, data=payload).json()

# ✅ RESULT
if response.get("ok"):
    print("✅ Message posted successfully!")
else:
    print("❌ Failed to post message")
    print(response)
