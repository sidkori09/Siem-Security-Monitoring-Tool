from email.mime.text import MIMEText
from datetime import datetime
import smtplib

def send_email_alert(incidents, sender_email, receiver_email, password):

    email_body = f"""
🚨 SECURITY INCIDENT ALERT 🚨

Time Detected: {datetime.now()}

Total Suspicious Events: {len(incidents)}

----------------------------------------
Detected Events:
----------------------------------------
"""

    for incident in incidents:
        email_body += incident + "\n"

    message = MIMEText(email_body)
    message["Subject"] = "🚨 SIEM Alert: Suspicious Activity Detected"
    message["From"] = sender_email
    message["To"] = receiver_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        server.send_message(message)
