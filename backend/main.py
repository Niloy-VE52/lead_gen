from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder
from utils.cost_tracker import add_cost

from dotenv import load_dotenv
from pathlib import Path

import traceback

# ==================================================
# ENV
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

# ==================================================
# SERVICES
# ==================================================

from scrapers.linkedin_scraper import (
    scrape_linkedin_jobs
)

from scrapers.repeatability import (
    calculate_repeatability
)

from scrapers.glassdoor_reviews import (
    fetch_reviews
)

from services.eligibility import (
    evaluate_leads
)

from services.raw_lead_builder import (
    build_raw_leads
)

from services.file_storage import (
    save_raw_leads
)

from services.enrichment import enrich_company

from services.hiring_pattern import (
    detect_hiring_pattern
)

from services.workload_signal import (
    detect_workload_signal
)

from services.company_filter import (
    company_size_valid
)

from services.scoring import score_lead

from services.decision import assign_decision

# ==================================================
# APP
# ==================================================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================================================
# ROUTES
# ==================================================

@app.post("/run-scraper")
def run_scraper(config: dict):

    try:

        print("\n========== STARTING SCRAPER ==========")
        print(config)

        # ----------------------------------
        # Step 1 - LinkedIn scrape
        # ----------------------------------

        jobs = scrape_linkedin_jobs(
            config
        )

        jobs = [
            job
            for job in jobs
            if job.get("companyEmployeeCount")
        ]

        jobs = [
            job for job in jobs
            if 50 <= job["companyEmployeeCount"] <= 1000
        ]

        add_cost("linkedin_scrape", 0.003)
        print(f"[COST] Scraped jobs: {len(jobs)}")
        
        print(
            f"Scraped {len(jobs)} jobs"
        )

        # ----------------------------------
        # Step 2 - Repeatability
        # ----------------------------------
        from collections import defaultdict

        unique_jobs = {}
        for job in jobs:
            company = job.get("companyName")
            if company and company not in unique_jobs:
                unique_jobs[company] = job
        jobs = list(unique_jobs.values())

        jobs = calculate_repeatability(
            jobs
        )

        add_cost("repeatability", 0.002)
        print(f"[COST] Repeatability processed: {len(jobs)}")

        print(
            f"After company-size filter: {len(jobs)}"
        )

        print(
            "Repeatability complete"
        )

        # ----------------------------------
        # Step 3 - Enrichment + Scoring
        # ----------------------------------

        processed = []

        for job in jobs:

            job = enrich_company(job)

            job = detect_hiring_pattern(job)

            job = detect_workload_signal(job)

            job = score_lead(job)

            job = assign_decision(job)

            processed.append(job)

        jobs = processed

        # ----------------------------------
        # Step 4 - Eligibility
        # ----------------------------------

        results = evaluate_leads(jobs)

        jobs = results["all"]

        print(
            f"Approved: {len(results['approved'])}"
        )

        print(
            f"Hold: {len(results['hold'])}"
        )

        print(
            f"Rejected: {len(results['rejected'])}"
        )

        # ----------------------------------
        # Step 4 - Glassdoor reviews
        # ----------------------------------

        if config.get("includeReviews"):

            print(
                "Fetching reviews..."
            )

            for job in jobs:

                company = job.get(
                    "companyName"
                )

                if not company:
                    continue

                job["reviews"] = (
                    fetch_reviews(
                        company
                    )
                )

        add_cost("glassdoor_reviews_batch", 0.001)

        # ----------------------------------
        # Step 5 - Build raw leads
        # ----------------------------------

        raw_leads = build_raw_leads(
            jobs
        )

        # ----------------------------------
        # Step 6 - Save file
        # ----------------------------------

        saved_file = save_raw_leads(
            raw_leads
        )

        print(
            f"Saved -> {saved_file}"
        )

        print(
            "\n========== COMPLETE ==========\n"
        )

        return jsonable_encoder({

            "success": True,

            "count": len(raw_leads),

            "approved": len(
                results["approved"]
            ),

            "hold": len(
                results["hold"]
            ),

            "rejected": len(
                results["rejected"]
            ),

            "jobs": jobs,

            "rawLeads": raw_leads,

            "savedFile": saved_file

        })

    except Exception as e:

        print(
            "\n========== ERROR =========="
        )

        traceback.print_exc()

        print(
            "===========================\n"
        )

        return {

            "success": False,

            "error": str(e)

        }