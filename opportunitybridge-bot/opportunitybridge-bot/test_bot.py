#!/usr/bin/env python3
"""
Quick test to verify Telegram bot can send a message.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import Config
import asyncio
from telegram import Bot
from telegram.error import TelegramError

async def send_test_message():
    """Send a test message to your configured Telegram channel."""
    print("🤖 Initializing bot with your token...")
    
    # Create bot instance using your token from config/settings.py
    bot = Bot(token=Config.TELEGRAM_TOKEN)
    
    # The message to send
    test_message = (
        "🚀 **OpportunityBridge Bot - System Test**\n\n"
        "✅ This is a successful test message from the bot!\n"
        "📊 *Workflow Status:* ONLINE\n"
        f"🎯 *Target Community:* {Config.TARGET_COMMUNITY.upper()}\n\n"
        "The bot is ready to filter and post job opportunities."
    )
    
    try:
        print(f"📤 Attempting to send message to: {Config.TELEGRAM_CHANNEL}")
        # Send the message
        await bot.send_message(
            chat_id=Config.TELEGRAM_CHANNEL,
            text=test_message,
            parse_mode='HTML'
        )
        print("✅ SUCCESS: Test message sent to Telegram!")
        return True
        
    except TelegramError as e:
        print(f"❌ FAILED: Could not send message. Error: {e}")
        print("\n🔧 Troubleshooting steps:")
        print("   1. Check if TELEGRAM_TOKEN in config/settings.py is correct")
        print("   2. Ensure the bot is an ADMIN in your Telegram channel")
        print("   3. Verify TELEGRAM_CHANNEL is correct (use @channelname or numeric ID)")
        return False

# Run the async function
if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    success = loop.run_until_complete(send_test_message())
    loop.close()
    
    if success:
        print("\n✨ Your Telegram bot integration is WORKING CORRECTLY!")
        print("   You can proceed with your demo video recording.")
    else:
        print("\n🔧 Please fix the issue above before recording your demo.")
