import requests

# ==========================
# ⚡ Set your bot info here
# ==========================
BOT_TOKEN = "8303991052:AAH0FPJgHScI7nILPRQTiQilQGDx5MqDh3c"      # <-- Replace with your bot token
CHAT_ID = "-1001326919647"       # <-- Replace with your channel @username OR numeric ID -1001234567890

# ==========================
# 📚 List of books to send
# ==========================
books = [
    "Book 1: Python Basics",
    "Book 2: Advanced Python",
    "Book 3: Automate with Telegram"
]

# ==========================
# Function to send message
# ==========================
def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        print(f"✅ Sent: {text}")
    else:
        print(f"❌ Failed to send: {text} | Response: {response.text}")

# ==========================
# Send all books to the channel
# ==========================
for book in books:
    send_message(f"📚 New Book Available: {book}")
