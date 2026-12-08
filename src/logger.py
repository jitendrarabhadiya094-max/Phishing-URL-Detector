
import logging
from pathlib import Path

log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    filename=log_dir / "security.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_activity(url, score, status):
    logging.info(
        "URL: %s | Risk Score: %s | Status: %s",
        url,
        score,
        status
    )
