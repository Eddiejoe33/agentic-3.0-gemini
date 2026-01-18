import requests

# 🔐 PUT YOUR REAL BOT TOKEN HERE
BOT_TOKEN = "8303991052:AAH0FPJgHScI7nILPRQTiQilQGDx5MqDh3c"

# 🌐 Telegram API URL
url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# 📩 Message data
data = {
    "chat_id": "-1003565085329"
    "text": "🤖 Bot is now posting to the channel!"
}

# 🚀 Send message
response = requests.post(url, data=data)

# 🧪 Print Telegram response
print(response.json())
