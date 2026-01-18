
import time
import schedule

# ===== CONFIGURE =====
bot_token = "8303991052:AAH0FPJgHScI7nILPRQTiQilQGDx5MqDh3c"
chat_id = "7974443292"
jobs_file = "jobs.json"
# =====================

def scrape_and_send():
    # For testing: a dummy job post immediately
    jobs = [
        "🚀 *Test Job Alert*\n🏢 Company: Example Inc\n💼 Role: Python Developer\n🌐 Apply: https://example.com\n🔗 GitHub: https://github.com/Eddiejoe33"
    ]

    # Load previously sent jobs
    try:
        with open(jobs_file, "r") as f:
            posted = json.load(f)
    except FileNotFoundError:
        posted = []

    new_jobs = [job for job in jobs if job not in posted]

    if new_jobs:
        for job_msg in new_jobs:
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            data = {"chat_id": chat_id, "text": job_msg, "parse_mode": "Markdown"}
            try:
                response = requests.post(url, data=data)
                result = response.json()
                if result.get("ok"):
                    print("✅ Message sent successfully!")
                else:
                    print(f"❌ Failed to send message: {result}")
            except Exception as e:
                print(f"❌ Error occurred: {e}")

        # Save sent jobs
        with open(jobs_file, "w") as f:
            json.dump(posted + new_jobs, f)
        print(f"📨 Sent {len(new_jobs)} new jobs")
    else:
        print("ℹ️ No new jobs to send today.")

# --- Test immediately ---
scrape_and_send()

# --- Schedule scraper 2 times a day ---
schedule.every().day.at("09:00").do(scrape_and_send)
schedule.every().day.at("18:00").do(scrape_and_send)

print("🚀 Telegram Job Scraper started! Running 2 times a day.")

# --- Keep script running ---
while True:
    schedule.run_pending()
    time.sleep(60)
