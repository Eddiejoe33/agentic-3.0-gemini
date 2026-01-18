import requests

BOT_TOKEN = "8590006046:AAHr9d8pUQEzcFV2NsxcwVtIjtXCgacXQnw"
CHAT_ID = "@RemoteJobsAlertsHQ"   # example: @RemoteJobsAlerts

# 1️⃣ Test the bot token
getme_url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
getme = requests.get(getme_url).json()
print("getMe response:", getme)

if not getme.get("ok"):
    print("❌ BOT TOKEN IS INVALID. STOPPING.")
    exit()

print("✅ Bot token is valid")

# 2️⃣ Send test message
send_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
payload = {
    "chat_id": CHAT_ID,
    "text": "✅ Test message from fresh bot"
}

send = requests.post(send_url, data=payload).json()
print("sendMessage response:", send)
