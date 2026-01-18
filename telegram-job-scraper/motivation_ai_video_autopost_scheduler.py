import os
import time
import schedule
from datetime import datetime
from pathlib import Path
import pyttsx3
import moviepy.editor as mp
import random
import string
import requests

# ------------------------------
# CONFIGURATION - Replace these
BOT_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"
CHANNEL_ID = "@DailyMotiv50"  # Telegram channel username
OUTPUT_FOLDER = "output"  # Folder where videos will be saved for TikTok
VIDEO_BG = "videos/bg.mp4"  # Background video file
# ------------------------------

# Ensure output folder exists
Path(OUTPUT_FOLDER).mkdir(parents=True, exist_ok=True)

# Example motivational messages
MOTIVATIONAL_MESSAGES = [
    "Every day is a chance to grow and be better than yesterday.",
    "Success comes to those who work for it tirelessly.",
    "Believe in yourself and your journey will be unstoppable.",
    "Mistakes are proof that you are trying. Keep going!",
    "Your potential is limitless; don't let fear stop you."
]

# Function to generate AI voice
def generate_voice(text, output_audio):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')
    # Use a matured male voice if available
    male_voice = next((v for v in voices if "male" in v.name.lower()), voices[0])
    engine.setProperty('voice', male_voice.id)
    engine.save_to_file(text, output_audio)
    engine.runAndWait()

# Function to create video with audio
def create_video_with_audio(message):
    # Generate random filename
    rand_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    audio_file = os.path.join(OUTPUT_FOLDER, f"audio_{rand_str}.mp3")
    video_file = os.path.join(OUTPUT_FOLDER, f"motivation_{rand_str}.mp4")

    # Generate voice
    print("🎙️ Generating AI voice...")
    generate_voice(message, audio_file)

    # Combine audio with background video
    print("🎥 Generating video...")
    video_clip = mp.VideoFileClip(VIDEO_BG)
    audio_clip = mp.AudioFileClip(audio_file)
    video_clip = video_clip.set_audio(audio_clip)
    video_clip.write_videofile(video_file, codec="libx264", audio_codec="aac", verbose=False, logger=None)

    return video_file

# Function to post video to Telegram
def post_to_telegram(video_path):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendVideo"
    with open(video_path, "rb") as video:
        data = {
            "chat_id": CHANNEL_ID,
            "caption": "🚀 Daily Motivation"
        }
        files = {"video": video}
        res = requests.post(url, data=data, files=files)
    if res.ok:
        print(f"✅ Posted to Telegram: {video_path}")
    else:
        print(f"❌ Failed to post: {res.text}")

# Full automation function
def post_motivation():
    print(f"🚀 Posting motivation at {datetime.now().strftime('%H:%M:%S')}")
    message = random.choice(MOTIVATIONAL_MESSAGES)
    video_path = create_video_with_audio(message)
    post_to_telegram(video_path)
    print(f"📁 Video saved for TikTok: {video_path}")

# Schedule: 3 times a day
schedule.every().day.at("08:00").do(post_motivation)  # Morning
schedule.every().day.at("14:00").do(post_motivation)  # Afternoon
schedule.every().day.at("20:00").do(post_motivation)  # Evening

print("🚀 AI Video Motivation Scheduler Started")
while True:
    schedule.run_pending()
    time.sleep(30)
