import requests

BOT_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"           # Replace with your actual bot token
CHANNEL_ID = "@DailyMotiv50"    # Replace with your Telegram channel username

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
data = {
    "chat_id": CHANNEL_ID,
    "text": "✅ Test message from motivational automation"
}

res = requests.post(url, data=data)
print(res.json())
