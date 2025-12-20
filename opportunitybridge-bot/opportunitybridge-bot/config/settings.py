import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TELEGRAM_TOKEN = os.getenv("8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI", "")
    TELEGRAM_CHANNEL = os.getenv("TELEGRAM_CHANNEL", "@DailyMotiv50")
    TARGET_COMMUNITY = "immigrants"
    DEMO_MODE = True

