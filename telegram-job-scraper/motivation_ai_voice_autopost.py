import requests
import random
import time
from gtts import gTTS
from datetime import datetime
import os

# ==============================
# 🔐 CONFIGURATION (EDIT ONLY THESE)
# ==============================

BOT_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"
CHANNEL_USERNAME = "@DailyMotiv50"

SECONDS_BETWEEN_POSTS = 8 * 60 * 60  # 8 hours

# ==============================
# 📢 MOTIVATIONAL TEXT
# ==============================

messages = [
    "Good morning. Stay focused. Small steps every day build greatness.",
    "Consistency beats motivation. Keep moving forward with discipline.",
    "Your future is built by what you do today. Stay consistent.",
    "Growth requires patience. Do not quit when it gets hard.",
    "Every day you show up, you are winning."
]

# ==============================
# 🎙️ GENERATE AI VOICE
# ==============================

def generate_voice(text, filename="voice.mp3"):
    tts = gTTS(text=text, lang="en", slow=False)
    tts.save(filename)

# ==============================
# 📤 SEND TELEGRAM MESSAGE
# ==============================

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_USERNAME,
        "text": f"🎙️ *Daily Motivation*\n\n{text}",
        "parse_mode": "Markdown"
    }

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print(f"✅ Posted at {datetime.now().strftime('%H:%M:%S')}")
    else:
        print("❌ Telegram error:", response.text)

# ==============================
# 🔁 AUTOPOST LOOP
# ==============================

def start_autopost():
    print("🚀 AI Voice Motivation Automation Started")
    print("🕗 Posting every 8 hours (Morning / Afternoon / Evening)\n")

    while True:
        message = random.choice(messages)

        print("🎙️ Generating AI voice...")
        generate_voice(message)

        print("📤 Posting to Telegram...")
        send_message(message)

        print("⏳ Waiting 8 hours...\n")
        time.sleep(SECONDS_BETWEEN_POSTS)

# ==============================
# ▶️ START
# ==============================

if __name__ == "__main__":
    start_autopost()
