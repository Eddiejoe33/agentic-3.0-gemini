import requests

TOKEN = "8593388408:AAEJonziI5h-TYpfkaDeAkN0mcEVdq5tv7E"
CHANNEL = "@RemoteJobsAlertsHQ"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = {
    "chat_id": CHANNEL,
    "text": "✅ Smartlife50bot test message. Channel posting works."
}

response = requests.post(url, data=data)
print(response.json())
