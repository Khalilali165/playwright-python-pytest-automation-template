
import os
from pathlib import Path

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


def _bool(name: str, default: bool = True) -> bool:
    value = os.getenv(name, str(default)).strip().lower()
    return value in {"1", "true", "yes", "on"}


BASE_URL = os.getenv("BASE_URL", "https://example.com/").rstrip("/") + "/"

HEADLESS = _bool("HEADLESS", True)

DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10000"))
NAVIGATION_TIMEOUT = int(os.getenv("NAVIGATION_TIMEOUT", "30000"))

TEST_USERNAME = os.getenv("TEST_USERNAME", "")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
