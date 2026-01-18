import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
from .filters import OpportunityFilter

class JobScraper:
    def __init__(self, target_community="immigrants"):
        self.filter_engine = OpportunityFilter(target_community)
        self.jobs = []
    
    def scrape_demo_source(self):
        """Demo method with sample data - perfect for hackathon demo!"""
        sample_jobs = [
            {
                "title": "Senior Python Developer - Fully Remote",
                "company": "TechGlobal Inc",
                "description": "Looking for Python developers. Visa sponsorship available for qualified international candidates. Great benefits package.",
                "url": "https://example.com/job/123",
                "date_posted": "2024-01-15"
            },
            {
                "title": "Data Analyst - Remote US",
                "company": "DataCorp",
                "description": "Must be US citizen. No relocation assistance. Onsite training required.",
                "url": "https://example.com/job/124",
                "date_posted": "2024-01-15"
            },
            {
                "title": "Frontend Engineer - Remote with Flexible Hours",
                "company": "InclusiveTech",
                "description": "Remote-first company. We provide assistive technology and support for disabled professionals. Visa support available.",
                "url": "https://example.com/job/125",
                "date_posted": "2024-01-15"
            }
        ]
        
        # Apply intelligent filtering
        filtered_jobs = []
        for job in sample_jobs:
            job_score = self.filter_engine.analyze_job(job)
            if job_score["community_match"]:
                job["filter_tags"] = job_score["matched_keywords"]
                job["community_score"] = job_score["score"]
                filtered_jobs.append(job)
        
        self.jobs = filtered_jobs
        return filtered_jobs
    
    def get_statistics(self):
        """Generate impact metrics for your hackathon presentation"""
        if not self.jobs:
            return {"total": 0, "matches": 0}
        
        return {
            "total_analyzed": 3,
            "community_matches": len(self.jobs),
            "match_rate": f"{(len(self.jobs)/3)*100:.1f}%",
            "primary_keywords": list(set([kw for job in self.jobs for kw in job.get("filter_tags", [])]))
        }

if __name__ == "__main__":
    scraper = JobScraper(target_community="immigrants")
    jobs = scraper.scrape_demo_source()
    print(f"Found {len(jobs)} relevant jobs for immigrants")
    for job in jobs:
        print(f"✓ {job['title']} - Tags: {job.get('filter_tags', [])}")
