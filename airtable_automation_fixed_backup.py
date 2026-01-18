# ----------------------------------------
# Fixed Airtable Automation Script
# ----------------------------------------

from pyairtable import Api

# ---------------------------
# Step 1: Airtable credentials
# ---------------------------
import os

import os

API_KEY = os.getenv("AIRTABLE_TOKEN")
BASE_ID = os.getenv("BASE_ID")

# Based on your actual tables - check what tables exist first
TABLE_NAME = "Job Automation Tracker"  # Only table that exists

# ---------------------------
# Step 2: Connect to base and table
# ---------------------------
api = Api(API_KEY)
base = api.base(BASE_ID)

# Connect to the table that actually exists
table = base.table(TABLE_NAME)

# ---------------------------
# Step 3: Read all records
# ---------------------------
print(f"\n=== Records in {TABLE_NAME} ===")
try:
    records = table.all()
    print(f"Found {len(records)} records:")
    
    for i, record in enumerate(records, 1):
        print(f"\nRecord #{i}:")
        for field_name, value in record['fields'].items():
            print(f"  {field_name}: {value}")
            
except Exception as e:
    print(f"Error reading {TABLE_NAME}: {e}")

# ---------------------------
# Step 4: Add a new record WITH CORRECT FIELD NAMES
# ---------------------------
# From your existing records, I can see these field names exist:
# - Date logged (ISO format string)
# - Job Title
# - Job URL  
# - Proposal Draft
# - Status

print(f"\n=== Adding New Record to {TABLE_NAME} ===")

# Create a new record with ACTUAL field names from your table
import datetime

new_record_data = {
    "Date logged": datetime.datetime.utcnow().isoformat() + "Z",
    "Job Title": "Python Developer Needed",
    "Job URL": "https://www.upwork.com/jobs/Python-Developer_~123456",
    "Proposal Draft": "I have experience with Python automation and Airtable integration.",
    "Status": "Draft"
}

try:
    added_record = table.create(new_record_data)
    print("✅ Record added successfully!")
    print(f"Record ID: {added_record['id']}")
    print("Fields added:")
    for field_name, value in added_record['fields'].items():
        print(f"  {field_name}: {value}")
        
except Exception as e:
    print(f"❌ Error adding record: {e}")

print("\n" + "="*50)
print("✅ Script completed successfully!")
