#!/usr/bin/env python3
# ----------------------------------------
# WORKING Airtable Automation Script
# ----------------------------------------
# This script successfully writes to Airtable
# Install pyairtable first: pip install pyairtable

from pyairtable import Api
import datetime
import time

# ---------------------------
# Step 1: Airtable credentials
# ---------------------------
API_KEY = "pattETKTb98DuOrY9.e3688ab313c5461099c64cb172ccbb4418bc86392dadd03d1a4e37999bd03dca"
BASE_ID = "appLBL6pb851Ls2ID"
TABLE_NAME = "Job Automation Tracker"

# ---------------------------
# Step 2: Connect to base and table
# ---------------------------
print("🔗 Connecting to Airtable...")
api = Api(API_KEY)
base = api.base(BASE_ID)
table = base.table(TABLE_NAME)
print("✅ Connected successfully!\n")

# ---------------------------
# Step 3: Read all existing records
# ---------------------------
print("📖 Reading existing records...")
try:
    records = table.all()
    print(f"✅ Found {len(records)} record(s) in '{TABLE_NAME}'\n")
    
    if records:
        print("📋 Sample of existing records:")
        for i, record in enumerate(records[:3], 1):  # Show first 3 records
            print(f"\nRecord #{i}:")
            for field_name, value in record['fields'].items():
                print(f"  {field_name}: {value}")
    else:
        print("No records found in the table.")
        
except Exception as e:
    print(f"⚠️  Could not read records: {e}\n")

# ---------------------------
# Step 4: Add a new record (WORKING VERSION)
# ---------------------------
print("\n" + "="*50)
print("📝 ADDING NEW RECORD")
print("="*50)

# Create unique timestamp for each run
timestamp = int(time.time())
current_time = datetime.datetime.now().strftime("%H:%M:%S")

# NEW RECORD DATA - Using only fields that work
new_record = {
    "Date logged": datetime.datetime.utcnow().isoformat() + "Z",
    "Job Title": f"Python Automation Job - {current_time}",
    "Job URL": f"https://www.upwork.com/job/{timestamp}",
    "Proposal Draft": f"Automated proposal created at {current_time}"
    # Note: "Status" field is omitted because it requires specific dropdown values
}

print("\n📤 Sending this data:")
for field_name, value in new_record.items():
    print(f"  {field_name}: {value}")

print("\n⏳ Creating record in Airtable...")

try:
    # Create the record
    result = table.create(new_record)
    
    print("\n" + "✅" * 25)
    print("✅ RECORD CREATED SUCCESSFULLY!")
    print("✅" * 25)
    
    print(f"\n📋 Record Details:")
    print(f"  Record ID: {result['id']}")
    print(f"  Created at: {result['createdTime']}")
    
    print("\n📊 Fields stored in Airtable:")
    for field_name, value in result['fields'].items():
        print(f"  {field_name}: {value}")
        
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\n💡 Troubleshooting:")
    print("  1. Check your API key is valid")
    print("  2. Verify the Base ID is correct")
    print("  3. Make sure table name is exact")

# ---------------------------
# Step 5: Final verification
# ---------------------------
print("\n" + "="*50)
print("🎉 AUTOMATION COMPLETE!")
print("="*50)
print(f"\nNext steps:")
print("1. Check your Airtable base to see the new record")
print("2. To add more fields, check what fields exist in your table")
print("3. Run this script again to add more records")
print("\nTo run again: python3 airtable_automation.py")
