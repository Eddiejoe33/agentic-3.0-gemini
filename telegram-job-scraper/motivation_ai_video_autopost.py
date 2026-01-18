import requests
import random
import time
import os
from gtts import gTTS
from datetime import datetime
import subprocess

# ==============================
# 🔐 CONFIG (EDIT ONLY THESE)
# ==============================

BOT_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"
CHANNEL_USERNAME = "@DaulyMotiv50"

SECONDS_BETWEEN_POSTS = 8 * 60 * 60  # 8 hours

BACKGROUND_VIDEO = "videos/bg.mp4"
OUTPUT_DIR = "output"

# ==============================
# 📢 MOTIVATION TEXT
# ==============================

messages = [
    "Discipline is choosing what you want most over what you want now.",
    "Consistency will take you where motivation cannot.",
    "Small progress every day builds unstoppable momentum.",
    "Your future self depends on what you do today.",
    "Stay focused. Stay patient. Results will come."
]

# ==============================
# 🎙️ VOICE GENERATION
# ==============================

def generate_voice(text, audio_file):
    tts = gTTS(text=text, lang="en", slow=False)
    tts.save(audio_file)

# ==============================
# 🎥 VIDEO GENERATION
# ==============================

def generate_video(text, audio_file, output_video):
    subtitle = text.replace("'", "").replace('"', '')

    cmd = [
        "ffmpeg", "-y",
        "-i", BACKGROUND_VIDEO,
        "-i", audio_file,
        "-filter_complex",
        f"drawtext=text='{subtitle}':fontcolor=white:fontsize=40:"
        f"x=(w-text_w)/2:y=h-200:box=1:boxcolor=black@0.5",
        "-shortest",
        "-c:a", "aac",
        output_video
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# ==============================
# 📤 TELEGRAM POST
# ==============================

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_USERNAME,
        "text": f"🎥 *Daily Motivation*\n\n{text}",
        "parse_mode": "Markdown"
    }
    requests.post(url, data=payload)

# ==============================
# 🔁 AUTO LOOP
# ==============================

def start():
    print("🚀 AI VIDEO MOTIVATION STARTED\n")

    while True:
        message = random.choice(messages)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        audio_file = f"voice_{timestamp}.mp3"
        output_video = f"{OUTPUT_DIR}/motivation_{timestamp}.mp4"

        print("🎙️ Generating voice...")
        generate_voice(message, audio_file)

        print("🎥 Generating video...")
        generate_video(message, audio_file, output_video)

        print("📤 Posting to Telegram...")
        send_message(message)

        os.remove(audio_file)

        print(f"✅ Video saved: {output_video}")
        print("⏳ Waiting 8 hours...\n")

        time.sleep(SECONDS_BETWEEN_POSTS)

# ==============================
# ▶️ START
# ==============================

if __name__ == "__main__":
    start()
