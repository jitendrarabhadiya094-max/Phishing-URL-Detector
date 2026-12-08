
import json
from datetime import datetime
from pathlib import Path


def save_report(url, indicators, score, status):

    report = {
        "timestamp": datetime.now().isoformat(),
        "url": url,
        "indicators": indicators,
        "risk_score": score,
        "status": status
    }

    report_dir = Path("reports")
    report_dir.mkdir(exist_ok=True)

    filename = datetime.now().strftime(
        "report_%Y%m%d_%H%M%S_%f.json"
    )

    report_path = report_dir / filename

    with open(report_path, "w") as file:
        json.dump(report, file, indent=4)

    print(f"\n[+] Report saved: {report_path}")
