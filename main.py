
from src.detector import analyze_url
from src.analyzer import calculate_risk
from src.report import save_report
from src.logger import log_activity


def main():

    print("=" * 45)
    print("       PHISHING URL DETECTOR")
    print("=" * 45)

    url = input("\nEnter URL: ").strip()

    if not url:
        print("[-] URL cannot be empty")
        return

    indicators = analyze_url(url)

    score, status = calculate_risk(indicators)

    print("\n[+] URL Analysis Started")
    print("-" * 45)

    if indicators:
        for item in indicators:
            print("[!] " + item)
    else:
        print("[+] No suspicious indicators detected")

    print("-" * 45)
    print(f"Risk Score : {score}/100")
    print(f"Status     : {status}")
    print("=" * 45)

    # Save JSON Report
    save_report(url, indicators, score, status)

    # Save Security Log
    log_activity(url, score, status)


if __name__ == "__main__":
    main()
