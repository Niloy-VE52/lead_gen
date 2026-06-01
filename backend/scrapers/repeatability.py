from apify_client import ApifyClient
from utils.helpers import normalize, STOP_WORDS

from dotenv import load_dotenv
from pathlib import Path

import traceback
import os

# Safe cache import (prevents crash if module missing)
try:
    from services.cache_store import REPEATABILITY_CACHE
except:
    REPEATABILITY_CACHE = {}

from utils.cost_tracker import add_cost

# ── Load .env ────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

def calculate_repeatability(extracted):

    token = os.getenv("APIFY_KEY")

    if not token:
        raise Exception("APIFY_KEY not found")

    client = ApifyClient(token)

    company_to_titles = {}

    # ── Build company → titles map ───────────────────────────
    for row in extracted:

        company = row.get("companyName")
        title = row.get("jobTitle") or ""

        if not company:
            continue

        company_to_titles.setdefault(company, [])

        if title and title not in company_to_titles[company]:
            company_to_titles[company].append(title)

    company_names = sorted(company_to_titles.keys())

    # HARD LIMIT (cost control)
    MAX_COMPANIES_PER_RUN = 5
    company_names = company_names[:MAX_COMPANIES_PER_RUN]

    print(f"\nChecking repeatability for {len(company_names)} companies")

    company_job_titles = {}

    # ── API LOOP ──────────────────────────────────────────────
    for company in company_names:

        # CACHE HIT (skip API completely)
        if company in REPEATABILITY_CACHE:
            company_job_titles[company] = REPEATABILITY_CACHE[company]
            continue

        job_titles = company_to_titles.get(company, [])

        # SKIP low value companies BEFORE API (cost saver)
        if len(job_titles) < 2:
            company_job_titles[company] = []
            continue

        try:

            job_title = " | ".join(job_titles[:3])[:60]

            print(f"\nChecking: {company}")
            print(f"Using title: {job_title}")

            repeat_input = {
                "job_title": job_title,
                "location": "",
                "jobs_entries": 15,
                "company_names": [company],
                "start_jobs": 0,
            }

            run = client.actor("JkfTWxtpgfvcRQn3p").call(
                run_input=repeat_input
            )

            # COST LOG ONLY AFTER SUCCESS
            add_cost("repeatability_call", 0.002)

            items = list(
                client.dataset(run.default_dataset_id).iterate_items()
            )

            print(f"Found {len(items)} related jobs")

            titles = [
                item.get("job_title") or item.get("jobTitle") or ""
                for item in items
            ]

            company_job_titles[company] = titles
            REPEATABILITY_CACHE[company] = titles

        except Exception as e:

            print(f"\nERROR FOR COMPANY: {company}")
            traceback.print_exc()

            company_job_titles[company] = []

    # ── SCORE CALCULATION ─────────────────────────────────────
    for row in extracted:

        company = row.get("companyName")
        normalized_title = normalize(row.get("jobTitle") or "")

        keywords = [
            w for w in normalized_title.split()
            if w not in STOP_WORDS and len(w) > 2
        ]

        titles_list = company_job_titles.get(company, [])

        count = sum(
            1 for t in titles_list
            if any(kw in normalize(t) for kw in keywords)
        )

        row["Repeatability"] = count

        print(f"{company} | {row.get('jobTitle')} | Score: {count}")

    print("\nRepeatability complete")

    return extracted