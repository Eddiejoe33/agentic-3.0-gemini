"""
Real Scraper for RemoteOK.io
This replaces the demo data with actual job listings.
"""
import requests
from bs4 import BeautifulSoup
import time
from .filters import OpportunityFilter

class RemoteOKScraper:
    def __init__(self, target_community="immigrants"):
        self.filter_engine = OpportunityFilter(target_community)
        self.jobs = []
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux armv7l) AppleWebKit/537.36'
        }
    
    def scrape(self):
        """Main function to scrape RemoteOK for Python jobs."""
        print("🌐 Connecting to RemoteOK...")
        url = "https://remoteok.io/remote-python-jobs"
        
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()  # Check for HTTP errors
            
            soup = BeautifulSoup(response.text, 'html.parser')
            job_table = soup.find('table', {'id': 'jobsboard'})
            
            if not job_table:
                print("⚠️  Could not find jobs table. Using demo data as fallback.")
                return self._get_fallback_data()
            
            # Find all job rows (they are 'tr' elements with 'job' class)
            job_rows = job_table.find_all('tr', class_='job')
            
            for job_row in job_rows:
                # Extract job data - RemoteOK has specific structure
                job_link = job_row.find('a', class_='preventLink')
                if not job_link:
                    continue
                    
                job_title_elem = job_row.find('h2', itemprop='title')
                company_elem = job_row.find('h3', itemprop='name')
                
                if job_title_elem and company_elem:
                    job = {
                        "title": job_title_elem.text.strip(),
                        "company": company_elem.text.strip(),
                        "description": self._extract_description(job_row),
                        "url": f"https://remoteok.io{job_link['href']}",
                        "date_posted": self._extract_date(job_row),
                        "source": "RemoteOK"
                    }
                    
                    # Apply your intelligent filtering
                    job_score = self.filter_engine.analyze_job(job)
                    if job_score["community_match"]:
                        job["filter_tags"] = job_score["matched_keywords"]
                        job["community_score"] = job_score["score"]
                        self.jobs.append(job)
            
            print(f"✅ Found {len(self.jobs)} relevant jobs after filtering.")
            return self.jobs
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Network error: {e}")
            return self._get_fallback_data()
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return self._get_fallback_data()
    
    def _extract_description(self, job_row):
        """Extract job description from the row."""
        desc_elem = job_row.find('div', class_='description')
        if desc_elem:
            # Get text and clean it up
            text = desc_elem.get_text(separator=' ', strip=True)
            return text[:250] + "..." if len(text) > 250 else text
        return "Description not available"
    
    def _extract_date(self, job_row):
        """Extract posting date."""
        time_elem = job_row.find('time')
        if time_elem and time_elem.has_attr('datetime'):
            return time_elem['datetime'][:10]  # Get YYYY-MM-DD
        return "Recent"
    
    def _get_fallback_data(self):
        """Provide demo data if scraping fails."""
        print("🔄 Using sample data for demonstration...")
        # Reuse your existing demo structure
        from .job_scraper import JobScraper
        demo_scraper = JobScraper(self.filter_engine.target_community)
        return demo_scraper.scrape_demo_source()

# Quick test if run directly
if __name__ == "__main__":
    scraper = RemoteOKScraper("immigrants")
    jobs = scraper.scrape()
    for job in jobs[:3]:  # Show first 3 jobs
        print(f"\n📌 {job['title']} at {job['company']}")
        print(f"   Tags: {job.get('filter_tags', ['No tags'])}")
        print(f"   Link: {job['url']}")
