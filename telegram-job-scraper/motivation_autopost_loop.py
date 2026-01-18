import requests
import random
import time
from datetime import datetime

# ==============================
# 🔐 CONFIGURATION (EDIT THESE)
# ==============================

BOT_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"
CHANNEL_USERNAME = "@DailyMotiv50"

POSTS_PER_DAY = 3
SECONDS_BETWEEN_POSTS = 8 * 60 * 60  # 8 hours

# ==============================
# 📢 MOTIVATIONAL MESSAGES
# ==============================

messages = [
    "💡 Keep going. Every line of code makes you better.",
    "🚀 Small progress every day beats waiting for perfection.",
    "🔥 Discipline will take you where motivation can't.",
    "🧠 Learn. Build. Repeat.",
    "💪 Your future self will thank you for not quitting today.",
    "⌛ Consistency compounds. Stay focused.",
    "📈 Every expert was once a beginner.",
    "⚡ Code. Learn. Grow.",
    "🌱 Growth happens when you stay consistent."
]

# ==============================
# 📤 SEND MESSAGE FUNCTION
# ==============================

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_USERNAME,
        "text": text
    }

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print(f"✅ Posted at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        print("❌ Failed to post")
        print(response.text)

# ==============================
# 🔁 AUTO-POST LOOP
# ==============================

def start_autopost():
    print("🚀 Motivation autopost started (3 posts/day)")
    print("⏳ Keep this terminal open...\n")

    while True:
        message = random.choice(messages)
        send_message(message)
        time.sleep(SECONDS_BETWEEN_POSTS)

# ==============================
# ▶️ START
# ==============================

if __name__ == "__main__":
    start_autopost()
