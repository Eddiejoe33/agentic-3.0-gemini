GITHUB_LINK= "https://github.com/EdwardJoel"
YOUR_NAME = "Edward Joel"

def create_proposal(lead):
    proposal = f"""
Hi {lead['Name']},

I noticed your project about '{lead['Project']}' at {lead['Company']},
and I believe I can help you achieve your goals.

I have experience in Python automation, data scraping, and other projects you can check on my GitHub portfolio:
{GITHUB_LINK}

Looking forward to collaborating with you!

Best regards,
{YOUR_NAME}
"""
    return proposal.strip()
