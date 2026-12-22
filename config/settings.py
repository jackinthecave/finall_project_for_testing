"""Central settings for the whole framework.

Everything that can change between environments (URL, browser, timeout)
lives here or in the JSON data files. No test contains hard coded data.
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
REPORT_DIR = ROOT / "reports"
LOG_DIR = ROOT / "logs"
SCREENSHOT_DIR = REPORT_DIR / "screenshots"


def ensure_dirs() -> None:
    """Create output folders if they do not exist yet."""
    for folder in (REPORT_DIR, LOG_DIR, SCREENSHOT_DIR):
        folder.mkdir(parents=True, exist_ok=True)


def load_json(filename: str):
    """Read a JSON file from the data folder and return its content."""
    with open(DATA_DIR / filename, "r", encoding="utf-8") as handle:
        return json.load(handle)


BASE_URL = os.getenv("TOOLSHOP_URL", "https://practicesoftwaretesting.com")
TIMEOUT = int(os.getenv("TOOLSHOP_TIMEOUT", "30"))
DEFAULT_BROWSER = os.getenv("TOOLSHOP_BROWSER", "chrome")
