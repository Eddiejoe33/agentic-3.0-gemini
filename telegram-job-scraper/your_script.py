import requests

BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnwO"
CHAT_ID = "@Badmus50bot"  # or group username/ID

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
data = {
    "chat_id": CHAT_ID,
    "text": "Test message from new bot"
}

response = requests.post(url, data=data).json()
print(response)
