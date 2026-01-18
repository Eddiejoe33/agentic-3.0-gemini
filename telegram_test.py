import requests
import time

TOKEN = "8593388408:AAEJonziI5h-TYpfkaDeAkN0mcEVdq5tv7E"  # Replace this with your bot token
CHANNEL = "@RemoteJobsAlertsHQ"       # Your channel username
MESSAGE = "🚀 Test message: Telegram job bot is fully working!"

while True:
    try:
        response = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            data={"chat_id": CHANNEL, "text": MESSAGE, "parse_mode": "Markdown"}
        )
        result = response.json()
        if result.get("ok"):
            print("Message sent successfully:", result)
            break
        else:
            print("Telegram API error, retrying:", result)
    except Exception as e:
        print("Connection failed, retrying in 5 seconds...", e)
    time.sleep(5)
