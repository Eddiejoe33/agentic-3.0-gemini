import smtplib
from email.mime.text import MIMEText

YOUR_EMAIL = "joeledward949@gmail.com"
APP_PASSWORD = "ljbalmowpmthhkwr"  # <-- correct app password

def send_email(to_email, subject, body):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = YOUR_EMAIL
    msg['To'] = to_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(YOUR_EMAIL, APP_PASSWORD)
        server.send_message(msg)

    print(f"✔ Email sent to {to_email}")
