
import requests
import time

# ==========================
# 🔹 Replace these
# ==========================
BOT_TOKEN = "8303991052:AAH0FPJgHScI7nILPRQTiQilQGDx5MqDh3c"
CHAT_ID = -1003565085329  # numeric channel ID from @getidsbot

# ==========================
# 🔹 Quotes list
# ==========================
quotes = [
    "💡 \"Success is not final, failure is not fatal: It is the courage to continue that counts.\"",
    "💡 \"The best way to get started is to quit talking and begin doing.\"",
    "💡 \"Don’t let yesterday take up too much of today.\"",
    "💡 \"Your limitation—it’s only your imagination.\"",
    "💡 \"Push yourself, because no one else is going to do it for you.\"",
    "💡 \"Great things never come from comfort zones.\"",
    "💡 \"Dream it. Wish it. Do it.\"",
    "💡 \"Stay focused and never give up.\"",
    "💡 \"The harder you work for something, the greater you’ll feel when you achieve it.\"",
    "💡 \"Don’t wait for opportunity. Create it.\""
]

# ==========================
# 🔹 Function to send message
# ==========================
def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text
    }
    response = requests.post(url, data=data)
    print(response.json())  # prints Telegram API response

# ==========================
# 🔹 Send all quotes with a delay
# ==========================
for quote in quotes:
    send_message(quote)
    time.sleep(2)  # wait 2 seconds between messages
exit()
clear

