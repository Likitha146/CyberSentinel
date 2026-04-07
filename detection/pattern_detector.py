RULES = {
    "failed login": ("Medium", 60),
    "unauthorized access": ("High", 90),
    "ERROR": ("High", 85),
    "TCP 9999": ("High", 95)
}

def detect_patterns(logs):
    results = []
    for log in logs:
        for rule, (sev, risk) in RULES.items():
            if rule.lower() in log.lower():
                results.append((log.strip(), sev, risk))
    return results