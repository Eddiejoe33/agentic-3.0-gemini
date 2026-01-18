import csv
from generate_proposal import create_proposal
from send_email import send_email
from airtable_logger import log_lead

def read_leads(file_path):
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

leads = read_leads("leads.csv")

for lead in leads:
    try:
        proposal = create_proposal(lead)
        send_email(lead['Email'], "Proposal for your project", proposal)
        log_lead(lead, proposal)
    except Exception as e:
        print(f"❌ Failed for {lead['Email']}: {e}")
        log_lead(lead, str(e), status="Failed")
