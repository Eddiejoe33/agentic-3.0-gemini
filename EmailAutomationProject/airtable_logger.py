import os
from pyairtable import Api
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get credentials from environment variables
API_KEY = os.getenv('AIRTABLE_API_KEY')
BASE_ID = os.getenv('AIRTABLE_BASE_ID', 'appLBL6pb851Ls2ID')  # Fallback to your ID
TABLE_NAME = "Job Automation"

def log_lead(lead, proposal, status="Sent"):
    """
    Logs a lead and proposal details to Airtable.
    
    Args:
        lead: dict with keys 'Name', 'Email', 'Company', 'Project'
        proposal: str - the proposal text
        status: str - "Sent" or "Failed" (default: "Sent")
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Initialize API connection
        api = Api(API_KEY)
        table = api.table(BASE_ID, TABLE_NAME)
        
        # Prepare the record
        record = {
            "Lead Name": lead['Name'],
            "Email": lead['Email'],
            "Company": lead['Company'],
            "Project": lead['Project'],
            "Proposal": proposal,
            "Date Sent": datetime.now().isoformat(),
            "Status": status
        }
        
        # Create the record in Airtable
        table.create(record)
        print(f"✅ Successfully logged {lead['Name']} to Airtable")
        return True
        
    except Exception as e:
        print(f"❌ Failed to log {lead['Name']}: {str(e)}")
        return False


# Test function to verify everything works
def test_logging():
    """Test the logging function with sample data"""
    print("🧪 Testing Airtable logging...")
    
    # Sample test lead
    test_lead = {
        "Name": "Test Client",
        "Email": "test@example.com",
        "Company": "Test Corp",
        "Project": "Website Development"
    }
    
    test_proposal = """Dear Test Client,

We're excited to propose our services for your Website Development project.
Our team will deliver a modern, responsive website within 4 weeks.

Best regards,
Your Team
"""
    
    # Try to log the test lead
    success = log_lead(test_lead, test_proposal)
    
    if success:
        print("🎉 Test passed! Check your Airtable base to see the new record.")
    else:
        print("⚠️ Test failed. Check your API key and network connection.")
    
    return success


if __name__ == "__main__":
    # Run the test when script is executed directly
    test_logging()
