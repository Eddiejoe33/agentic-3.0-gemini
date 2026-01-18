#!/usr/bin/env python3
"""
OpportunityBridge Bot - Main Execution Script
Run this to execute the complete pipeline.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import Config
from scraper.job_scraper import JobScraper
from bot.telegram_bot import send_to_telegram
import json

def display_banner():
    print("=" * 60)
    print("OPPORTUNITYBRIDGE BOT - Intelligent Job Filtering System")
    print("=" * 60)
    print(f"Target Community: {Config.TARGET_COMMUNITY.upper()}")
    print(f"Mission: Filtering opportunities for {Config.TARGET_COMMUNITY}")
    print("=" * 60)

def main():
    display_banner()
    
    # 1. Initialize and scrape
    print("\n[1] 🔍 Scraping and analyzing job opportunities...")
    scraper = JobScraper(target_community=Config.TARGET_COMMUNITY)
    jobs = scraper.scrape_demo_source()
    
    if not jobs:
        print("❌ No relevant jobs found for your target community.")
        return
    
    print(f"✅ Found {len(jobs)} highly relevant jobs!")
    
    # 2. Display results
    print("\n[2] 📊 Matching Opportunities:")
    for i, job in enumerate(jobs, 1):
        tags = job.get('filter_tags', [])
        print(f"{i}. {job['title']}")
        print(f"   Company: {job['company']}")
        print(f"   Relevance Tags: {', '.join(tags) if tags else 'General'}")
        print(f"   Link: {job['url']}")
        print()
    
    # 3. Generate impact report
    print("\n[3] 📈 Impact Metrics:")
    stats = scraper.get_statistics()
    for key, value in stats.items():
        print(f"   {key.replace('_', ' ').title()}: {value}")
    
    # 5. Save results for demo
    print("\n[5] 💾 Saving results to 'opportunities_output.json'...")
    with open('opportunities_output.json', 'w') as f:
        json.dump({
            "target_community": Config.TARGET_COMMUNITY,
            "jobs_found": len(jobs),
            "jobs": jobs,
            "metrics": stats
        }, f, indent=2)
    
    print("\n" + "=" * 60)
    print("✨ Pipeline complete! Your project is hackathon-ready.")
    print("=" * 60)

if __name__ == "__main__":
    main()
