import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Telegram Bot Settings
    # REPLACE THE TEXT BETWEEN THE QUOTES WITH YOUR REAL TOKEN
    TELEGRAM_TOKEN = "8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI"
    
    # Your Telegram channel username or ID
    TELEGRAM_CHANNEL = "@DailyMotiv50"
    
    # Target Community Focus
    TARGET_COMMUNITY = "immigrants"
    
    # Job Sources (Demo mode - uses sample data)
    DEMO_MODE = True
