import requests

# Your bot token and numeric channel ID
BOT_TOKEN = "8303991052:AAH0FPJgHScI7nILPRQTiQilQGDx5MqDh3c"
CHAT_ID = -1003565085329  # replace with numeric channel ID from @getidsbot

# List of quotes to test
quotes = [
    "💡 \"Success is not final, failure is not fatal: It is the courage to continue that counts.\"",
    "💡 \"The best way to get started is to quit talking and begin doing.\"",
    "💡 \"Don’t let yesterday take up too much of today.\"",
    "💡 \"Your limitation—it’s only your imagination.\"",
    "💡 \"Push yourself, because no one else is going to do it for you.\""
]

# Function to send messages
def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text
    }
    response = requests.post(url, data=data)
    print(response.json())

# Send each quote with a short delay
import time
for quote in quotes:
    send_message(quote)
    time.sleep(2)  # wait 2 seconds between messages
