# 🔐 Phishing URL Detector

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-green)
![Project](https://img.shields.io/badge/Type-Cybersecurity%20CLI-orange)

A Python-based command-line tool that analyzes URLs for suspicious indicators and calculates a heuristic risk score to help identify potentially malicious links.

## 🎯 Project Objective

The objective of this project is to understand how suspicious URLs can be analyzed using Python and basic cybersecurity techniques.

## ✨ Features

- URL format validation
- Detects unusually long URLs
- Identifies URLs using HTTP instead of HTTPS
- Detects IP addresses used as hostnames
- Checks suspicious keywords
- Identifies known URL shorteners
- Detects suspicious `@` symbols
- Detects Punycode domains
- Calculates a heuristic risk score
- Generates JSON reports
- Stores activity logs

## 🛠️ Technologies Used

- Python
- Kali Linux
- Regular Expressions
- URL Parsing
- JSON
- Logging

## 📂 Project Structure

```text
01_Pishing_URL_Detector/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── detector.py
│   ├── analyzer.py
│   ├── report.py
│   └── logger.py
├── reports/
├── logs/
└── venv/
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/jitendrarabhadi094-max/Phishing-URL-Detector.git
```

Enter the project directory:

```bash
cd Phishing-URL-Detector
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Usage

Run the application:

```bash
python main.py
```

Enter a URL when prompted.

## 📊 Example Output

```text
Enter URL: https://example.com

No suspicious indicators detected

Risk Score : 0/100
Status     : LOW RISK
```

## ⚠️ Risk Scoring

The tool uses heuristic rules to assign risk points to suspicious URL indicators.

- 0–29: LOW RISK
- 30–59: SUSPICIOUS
- 60–100: HIGH RISK

These scores are indicators only, not proof that a URL is safe or malicious.

## 🔒 Limitations & Safety

- This tool analyzes URL strings locally.
- It does not open or visit submitted URLs.
- It does not guarantee detection of every phishing URL.
- A LOW RISK result does not guarantee a URL is safe.
- Use only for educational and authorized security analysis.

## 🚀 Future Improvements

- Improve URL detection rules
- Add automated test cases
- Enhance reporting
- Add domain reputation checks

## 👨‍💻 Author

**GitHub:** [jitendrarabhadi094-max](https://github.com/jitendrarabhadi094-max)

Cybersecurity Learner | Python | Kali Linux | Networking

---

*Built as a hands-on cybersecurity learning project.*
