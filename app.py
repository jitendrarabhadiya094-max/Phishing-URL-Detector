from flask import Flask, render_template, request
import json
from pathlib import Path

from src.detector import analyze_url
from src.analyzer import calculate_risk
from src.report import save_report
from src.logger import log_activity

app = Flask(__name__)



def get_scan_stats():
    stats = {"total": 0, "suspicious": 0, "high": 0}
    report_dir = Path("reports")

    if report_dir.exists():
        for file in report_dir.glob("*.json"):
            try:
                with file.open("r") as report_file:
                    report = json.load(report_file)

                stats["total"] += 1

                if report.get("status") == "SUSPICIOUS":
                    stats["suspicious"] += 1
                elif report.get("status") == "HIGH RISK":
                    stats["high"] += 1

            except (json.JSONDecodeError, OSError):
                continue

    return stats


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    url = ""

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if url:
            indicators = analyze_url(url)
            score, status = calculate_risk(indicators)

            save_report(url, indicators, score, status)
            log_activity(url, score, status)

            result = {
                "score": score,
                "status": status,
                "indicators": indicators
            }

    return render_template(
        "index.html",
        result=result,
        url=url,
        stats=get_scan_stats()
    )



@app.route("/history")
def history():
    report_dir = Path("reports")
    reports = []

    if report_dir.exists():
        files = sorted(
            report_dir.glob("*.json"),
            key=lambda file: file.stat().st_mtime,
            reverse=True
        )

        for file in files:
            try:
                with file.open("r") as report_file:
                    reports.append(json.load(report_file))
            except (json.JSONDecodeError, OSError):
                continue

    return render_template("history.html", reports=reports)

if __name__ == "__main__":
    app.run(debug=True)
