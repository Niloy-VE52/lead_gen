from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder

from dotenv import load_dotenv
from pathlib import Path

import os
import traceback

# ── Load .env ────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

print("APIFY_KEY:", os.getenv("APIFY_KEY"))

# ── Import scrapers AFTER loading env ────────────────────────
from scrapers.linkedin_scraper import (
    scrape_linkedin_jobs
)

from scrapers.repeatability import (
    calculate_repeatability
)

from scrapers.glassdoor_reviews import (
    fetch_reviews
)

# ── FastAPI app ──────────────────────────────────────────────
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Route ────────────────────────────────────────────────────
@app.post("/run-scraper")
def run_scraper(config: dict):

    try:

        print("\n========== STARTING SCRAPER ==========")
        print("Received config:")
        print(config)

        jobs = scrape_linkedin_jobs(config)

        print(f"LinkedIn scraper returned {len(jobs)} jobs")

        jobs = calculate_repeatability(jobs)

        print("Repeatability calculation complete")

        if config.get("includeReviews"):

            print("Fetching reviews...")

            for job in jobs:

                company = job.get("companyName")

                if not company:
                    continue

                reviews = fetch_reviews(company)

                job["reviews"] = reviews

        print("========== SCRAPER COMPLETE ==========\n")

        return jsonable_encoder({
            "success": True,
            "count": len(jobs),
            "jobs": jobs
        })

    except Exception as e:

        print("\n========== ERROR ==========")
        traceback.print_exc()
        print("===========================\n")

        return {
            "success": False,
            "error": str(e)
        }