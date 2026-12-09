import unittest
from src.detector import analyze_url


class TestPhishingDetector(unittest.TestCase):

    def test_valid_https_url(self):
        result = analyze_url("https://example.com")
        self.assertEqual(result, [])

    def test_http_url(self):
        result = analyze_url("http://example.com")
        self.assertIn("HTTPS is not used", result)

    def test_suspicious_keyword(self):
        result = analyze_url("http://example.com/login")
        self.assertIn("Suspicious keyword: login", result)

    def test_url_shortener(self):
        result = analyze_url("http://bit.ly/login")
        self.assertIn("URL shortener detected", result)

    def test_invalid_url(self):
        result = analyze_url("hello")
        self.assertIn("Invalid URL format", result)


if __name__ == "__main__":
    unittest.main()
