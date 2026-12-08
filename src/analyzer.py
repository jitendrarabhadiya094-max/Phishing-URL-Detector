
def calculate_risk(indicators):

    score = 0

    if "Invalid URL format" in indicators:
        return 0, "INVALID URL"

    for item in indicators:

        if item == "Long URL detected":
            score += 15

        elif item == "HTTPS is not used":
            score += 10

        elif item == "IP address used instead of domain":
            score += 30

        elif item.startswith("Suspicious keyword:"):
            score += 10

        elif item == "URL shortener detected":
            score += 20

        elif item == "Suspicious @ symbol detected":
            score += 20

        elif item == "Punycode domain detected":
            score += 20

    score = min(score, 100)

    if score >= 60:
        status = "HIGH RISK"

    elif score >= 30:
        status = "SUSPICIOUS"

    else:
        status = "LOW RISK"

    return score, status
