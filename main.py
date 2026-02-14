from log_reader import read_logs
from detector import detect_threats
from reporter import save_report
from email_alert import send_email_alert

LOG_FILE = "logs/sample.log"
REPORT_FILE = "reports/incidents.txt"

SENDER_EMAIL = "siddharthkori2012@gmail.com"
RECEIVER_EMAIL = "sanketkori51@gmail.com"
EMAIL_PASSWORD = "shrzbifkzmpfbiag"

def main():
    logs = read_logs(LOG_FILE)
    incidents = detect_threats(logs)

    if incidents:
        print("⚠️ Suspicious activity detected!")
        save_report(incidents, REPORT_FILE)
        send_email_alert(incidents, SENDER_EMAIL, RECEIVER_EMAIL, EMAIL_PASSWORD)
    else:
        print("✅ No threats detected.")

if __name__ == "__main__":
    main()
