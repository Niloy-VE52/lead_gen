from dotenv import load_dotenv
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

APIFY_KEY = os.getenv("APIFY_KEY")

print("APIFY KEY:", APIFY_KEY)