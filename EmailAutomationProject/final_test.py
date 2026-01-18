import os
from pyairtable import Table
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('AIRTABLE_API_KEY')
BASE_ID = os.getenv('AIRTABLE_BASE_ID', 'appLBL6pb851Ls2ID')
TABLE_NAME = "Job Automation"

print("=== FINAL AIRTABLE CONNECTION TEST ===")
print(f"Using token: {API_KEY[:15]}...")
print(f"Base ID: {BASE_ID}")
print(f"Table: {TABLE_NAME}")
print("")

try:
    # Direct connection - simplest method
    table = Table(API_KEY, BASE_ID, TABLE_NAME)
    print("✅ Step 1: API connection successful")
    
    # Try to list records
    records = table.all()
    print(f"✅ Step 2: Found {len(records)} existing records")
    
    # Create a test record
    test_data = {
        "Lead Name": "Connection Verified",
        "Email": "verified@example.com",
        "Company": "Verification Test",
        "Project": "Python Script Test",
        "Status": "Verified",
        "Proposal": "This record was created automatically by the Python script to verify the connection is working correctly."
    }
    
    result = table.create(test_data)
    print(f"✅ Step 3: Created test record with ID: {result['id']}")
    
    print("\n" + "="*50)
    print("🎉 SUCCESS! EVERYTHING WORKS!")
    print("="*50)
    print("\nCheck your Airtable base now.")
    print("You should see a new record named 'Connection Verified'")
    print("\nNext: Run your main script: python3 airtable_logger.py")
    
except Exception as e:
    print(f"❌ ERROR: {e}")
    print("\nTroubleshooting:")
    print("1. BASE_ID might be wrong. Check at airtable.com/api")
    print("2. Table name might be different than 'Job Automation'")
    print("3. Token might need a few minutes to activate")
