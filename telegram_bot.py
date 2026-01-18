import requests

# ===== CONFIGURE =====
bot_token = "AAH0FPJgHScI7nILPRQTiQilQGDx5MqDh3c"  # Your bot token
chat_id = "8323559534"                              # Your user ID
# ====================

print("📨 Telegram Bot Interactive Sender")
print("Type your message and press Enter. Type 'exit' to quit.")

while True:
    message = input("\nMessage: ")
    if message.lower() == "exit":
        print("Exiting...")
        break

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = {"chat_id": chat_id, "text": message}

    try:
        response = requests.post(url, data=data)
        result = response.json()
        if result.get("ok"):
            print("✅ Message sent successfully!")
        else:
            print(f"❌ Failed to send message: {result}")
    except Exception as e:
        print(f"❌ Error occurred: {e}")
