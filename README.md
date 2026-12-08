
# Phishing URL Detector

## Project Overview
A Python-based Command Line Interface (CLI)
tool that analyzes URLs and identifies
potential phishing indicators.

## Features
- URL validation
- HTTPS protocol checking
- IP address detection
- Suspicious keyword detection
- URL shortener detection
- Suspicious symbol detection
- Risk score calculation
- JSON security reports
- Security activity logging

## Technologies
- Python 3
- Regular Expressions
- URL Parsing
- JSON
- Logging
- IP Address Validation

## Installation

git clone YOUR_REPOSITORY_URL

cd 01_Pishing_URL_Detector

python3 -m venv venv

source venv/bin/activate

## Run Project

python main.py

## Project Structure

main.py
src/
    detector.py
    analyzer.py
    report.py
    logger.py
reports/
logs/
tests/

## Limitations
This tool uses heuristic-based URL analysis.
It does not guarantee that a URL is safe
or malicious.

## Author
Cybersecurity Mini Project
