# airtable_logger_fixed.py
import os
from pyairtable import Table
from datetime import datetime
from dotenv import load_dotenv

# 1. Load your API key from .env file
load_dotenv()

# 2. Your credentials (DO NOT EDIT THESE LINES - they read from .env)
API_KEY = os.getenv('AIRTABLE_API_KEY')
BASE_ID = "appLBL6pb851Ls2ID"  # Your Base ID

# 3. CORRECT TABLE IDENTIFIER - Use EITHER the Name OR the ID below:
# Option A: Use the Table NAME (with exact spaces/capitalization)
TABLE_NAME = "Job Automation Tracker"
# Option B: Use the Table ID (more reliable)
# TABLE_NAME = "tblXIipY8wAMU5asl"

# 4. Initialize connection to Airtable
table = Table(API_KEY, BASE_ID, TABLE_NAME)

def log_lead(lead, proposal, status="Draft "):
    """
    Logs a lead and proposal to your 'Job Automation Tracker' table.
    
    IMPORTANT: Uses the CORRECT field names for your table:
    - 'Name' (not 'Lead Name')
    - 'Job Title' (not 'Company')
    - 'Job URL' (not 'Email' - but we put email here for now)
    - 'Proposal Draft' (not 'Proposal')
    - 'Status'
    - 'Date logged' (auto-filled)
    """
    try:
        # Create record with CORRECT field names for YOUR table
        record_data = {
            "Name": lead['Name'],                     # Field: 'Name'
            "Job Title": lead['Company'],             # Field: 'Job Title' 
            "Job URL": f"mailto:{lead['Email']}",     # Field: 'Job URL' (using email as placeholder)
            "Proposal Draft": proposal,               # Field: 'Proposal Draft'
            "Status": status,                         # Field: 'Status'
            "Date logged": datetime.now().isoformat() + "Z"  # Field: 'Date logged'
        }
        
        # Send to Airtable
        result = table.create(record_data)
        print(f"✅ SUCCESS! Logged '{lead['Name']}' to Airtable")
        print(f"   Record ID: {result['id']}")
        return True
        
    except Exception as e:
        print(f"❌ FAILED to log '{lead['Name']}': {e}")
        return False

# 5. TEST FUNCTION - Run this to verify everything works
def test_connection():
    print("🧪 Testing Airtable Connection...")
    print(f"   Base: {BASE_ID}")
    print(f"   Table: {TABLE_NAME}")
    print("=" * 50)
    
    # Test with sample data
    test_lead = {
        "Name": "Python Script Test",
        "Email": "test@example.com",
        "Company": "Test Automation Inc"
    }
    
    test_proposal = "This proposal was created automatically by the Python script to verify the connection is working correctly."
    
    # Try to log the test lead
    success = log_lead(test_lead, test_proposal, "Draft ")
    
    if success:
        print("=" * 50)
        print("🎉 CONGRATULATIONS! Everything is working!")
        print("   Check your Airtable base - you should see a new")
        print("   record named 'Python Script Test'")
    else:
        print("=" * 50)
        print("⚠️  Test failed. Check the error message above.")
        print("   Common issues:")
        print("   1. .env file missing or wrong API key")
        print("   2. Token doesn't have permission for this base")
        print("   3. Field names in script don't match your table")

# 6. Run test when script is executed directly
if __name__ == "__main__":
    test_connection()
