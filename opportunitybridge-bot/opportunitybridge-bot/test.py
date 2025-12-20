cat > config/settings.py << 'EOF'
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Telegram Bot Settings (Optional for demo)
    TELEGRAM_TOKEN = os.getenv("8483715910:AAGSVSjcsAeadQ2yM8ul9tDtZgiU_KiAguI", "")
    TELEGRAM_CHANNEL = os.getenv("@DailyMotiv50", "@YourChannel")
    
    # Target Community Focus - CHANGE THIS FOR YOUR HACKATHON
    TARGET_COMMUNITY = "immigrants"  # Options: "immigrants", "refugees", "disabled", "neurodiverse"
    
    # Job Sources (Demo mode - will use sample data)
    DEMO_MODE = True
EOF

