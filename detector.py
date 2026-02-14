SUSPICIOUS_KEYWORDS = ["ERROR", "CRITICAL", "Failed", "brute force"]

def detect_threats(log_lines):
    incidents = []
    for line in log_lines:
        for keyword in SUSPICIOUS_KEYWORDS:
            if keyword.lower() in line.lower():
                incidents.append(line.strip())
    return incidents
