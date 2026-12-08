
import re
import ipaddress
from urllib.parse import urlparse


def analyze_url(url):

    result = []

    parsed = urlparse(url)

    # URL validation
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return ["Invalid URL format"]

    hostname = parsed.hostname.lower()

    # URL length check
    if len(url) > 75:
        result.append("Long URL detected")

    # HTTPS check
    if parsed.scheme == "http":
        result.append("HTTPS is not used")

    # IP address check
    try:
        ipaddress.ip_address(hostname)
        result.append("IP address used instead of domain")
    except ValueError:
        pass

    # Suspicious keywords
    keywords = ["login", "verify", "account", "bank", "password"]

    for word in keywords:
        if word in url.lower():
            result.append(f"Suspicious keyword: {word}")

    # URL shortener check
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd"
    ]

    if hostname in shorteners:
        result.append("URL shortener detected")

    # Suspicious symbols
    if "@" in url:
        result.append("Suspicious @ symbol detected")

    if "xn--" in hostname:
        result.append("Punycode domain detected")

    return result
