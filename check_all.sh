#!/bin/bash

echo "=============================="
echo "📂 Python scripts in current folder:"
ls *.py
echo "=============================="

echo "🐍 Virtual environment status:"
which python3
echo "=============================="

echo "📦 Installed Python packages (requests, bs4, selenium, etc.):"
pip list | grep -E "requests|bs4|selenium|telegram"
echo "=============================="

echo "📄 First 10 lines of your main scraping script (if exists):"
if [ -f telegram_job_scraper.py ]; then
    head -n 10 telegram_job_scraper.py
else
    echo "telegram_job_scraper.py not found."
fi
echo "=============================="

echo "🤖 Test Telegram bot posting:"
if [ -f telegram_test.py ]; then
    python3 telegram_test.py
else
    echo "telegram_test.py not found."
fi
echo "=============================="
