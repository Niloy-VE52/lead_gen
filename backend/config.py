from dotenv import load_dotenv
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

APIFY_KEY = os.getenv("APIFY_KEY")

MAX_EMPLOYEE_COUNT = 1100
MIN_TARGET_SIZE = 30
MAX_TARGET_SIZE = 1000

ALLOWED_INDUSTRIES = [
    "saas",
    "software",
    "ecommerce",
    "fintech",
    "healthtech",
    "legaltech"
]

AUTO_REJECT_INDUSTRIES = [
    "staffing",
    "recruiting",
    "outsourcing",
    "agency",
    "consulting"
]

BLOCKED_ROLES = [
    "ai",
    "machine learning",
    "data scientist",
    "architect",
    "research",
    "vp",
    "director"
]
