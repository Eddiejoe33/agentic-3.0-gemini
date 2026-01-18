import os
from pyairtable import Api
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('AIRTABLE_API_KEY')
BASE_ID = os.getenv('AIRTABLE_BASE_ID', 'appLBL6pb851Ls2ID')

print("=== Airtable Connection Test ===")
print(f"Token starts with: {API_KEY[:10] if API_KEY else 'NO KEY'}")
print("")

if not API_KEY:
    print("❌ ERROR: No API key found in .env file")
    print("Make sure .env file exists and has AIRTABLE_API_KEY=your_token")
elif not API_KEY.startswith('pat'):
    print(f"❌ ERROR: Wrong token type. Found: {API_KEY[:10]}...")
    print("Airtable tokens MUST start with 'pat' (Personal Access Token)")
    print("Get a new token from: https://airtable.com/create/tokens")
else:
    try:
        print("✅ Token format looks correct")
        api = Api(API_KEY)
        
        # Try to list tables in your base
        print("Attempting to connect to your base...")
        
        # This is the direct approach
        from pyairtable import Table
        table = Table(API_KEY, BASE_ID, "Job Automation")
        
        # Count existing records
        records = table.all()
        print(f"✅ SUCCESS! Connected to 'Job Automation' table")
        print(f"✅ Found {len(records)} existing records")
        
        # Try to create a test record
        test_record = {
            "Lead Name": "Connection Test",
            "Email": "test@example.com",
            "Company": "Test Corp",
            "Status": "Test",
            "Project": "Verifying Connection"
        }
        
        created = table.create(test_record)
        print(f"✅ Created test record with ID: {created['id']}")
        print("🎉 Everything works! Check your Airtable base to see the new record.")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\nTroubleshooting:")
        print("1. Verify token has correct permissions (data.records:write)")
        print("2. Check BASE_ID is correct")
        print("3. Ensure table name is exactly 'Job Automation'")
