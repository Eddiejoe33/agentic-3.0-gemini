import requests
import random
import time

# ==============================
# 🔐 CONFIGURATION (EDIT THESE)
# ==============================

BOT_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"
CHANNEL_USERNAME = "@DailyMotiv50"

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
    "📈 Every expert was once a beginner."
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
        print("✅ Message posted successfully!")
    else:
        print("❌ Failed to post message")
        print(response.text)

# ==============================
# ▶️ RUN IMMEDIATELY
# ==============================

if __name__ == "__main__":
    message = random.choice(messages)
    send_message(message)
