import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Telegram Bot Settings (Optional for demo)
    TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
    TELEGRAM_CHANNEL = os.getenv("TELEGRAM_CHANNEL", "@YourChannel")
    
    # Target Community Focus - CHANGE THIS FOR YOUR HACKATHON
    TARGET_COMMUNITY = "immigrants"  # Options: "immigrants", "refugees", "disabled", "neurodiverse"
    
    # Job Sources (Demo mode - will use sample data)
    DEMO_MODE = True
