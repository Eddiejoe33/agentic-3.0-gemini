# mailchimp_sender.py - Function to add leads to Mailchimp
import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

def add_to_mailchimp(company_name, company_email):
    """Adds a lead to Mailchimp, triggering your proposal automation."""
    
    # 1. Get your credentials
    api_key = os.getenv('MAILCHIMP_API_KEY')
    audience_id = os.getenv('MAILCHIMP_AUDIENCE_ID')
    
    if not api_key or not audience_id:
        print("❌ ERROR: Missing Mailchimp API key or Audience ID in .env file")
        return False, "Configuration error"
    
    # 2. Prepare the Mailchimp request
    data_center = api_key.split('-')[-1]  # Extracts 'us6' from your key
    url = f"https://{data_center}.api.mailchimp.com/3.0/lists/{audience_id}/members"
    
    contact_data = {
        "email_address": company_email,
        "status": "subscribed",  # This triggers the automation immediately
        "merge_fields": {
            "FNAME": company_name  # Mailchimp's standard first name field
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    # 3. Send the request
    try:
        print(f"   📤 Adding {company_name} to Mailchimp...")
        response = requests.post(url, headers=headers, data=json.dumps(contact_data))
        response.raise_for_status()  # Check for errors
        
        result = response.json()
        print(f"   ✅ Added to Mailchimp. Status: {result.get('status')}")
        return True, result.get('id', '')
        
    except requests.exceptions.HTTPError as e:
        error_detail = "Unknown error"
        if e.response is not None:
            try:
                error_json = e.response.json()
                error_detail = error_json.get('detail', str(e))
            except:
                error_detail = e.response.text
        print(f"   ❌ Mailchimp API Error: {error_detail}")
        return False, error_detail
        
    except Exception as e:
        print(f"   ❌ General Error: {e}")
        return False, str(e)

# Quick test function
if __name__ == "__main__":
    print("🧪 Testing Mailchimp connection...")
    test_success, msg = add_to_mailchimp("Test Company", "test@example.com")
    if test_success:
        print("🎉 Test passed! Check your Mailchimp audience for 'Test Company'.")
    else:
        print(f"⚠️  Test failed: {msg}")
