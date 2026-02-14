from datetime import datetime

def save_report(incidents, report_path):
    with open(report_path, 'a') as file:
        file.write(f"\n--- Incident Report ({datetime.now()}) ---\n")
        for incident in incidents:
            file.write(incident + "\n")
