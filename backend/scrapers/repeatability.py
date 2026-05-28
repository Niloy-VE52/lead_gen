from apify_client import ApifyClient
from utils.helpers import normalize, STOP_WORDS

from dotenv import load_dotenv
from pathlib import Path

import traceback
import os

# ── Load .env ────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

print("TOKEN INSIDE REPEATABILITY:", os.getenv("APIFY_KEY"))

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

        if company not in company_to_titles:
            company_to_titles[company] = []

        if title and title not in company_to_titles[company]:
            company_to_titles[company].append(title)

    company_names = list(company_to_titles.keys())

    print(f"\nChecking repeatability for {len(company_names)} companies")

    company_job_titles = {}

    # ── Run repeatability actor ──────────────────────────────
    for company in company_names:

        try:

            job_titles = company_to_titles.get(company, [])

            if not job_titles:
                company_job_titles[company] = []
                continue

            job_title = job_titles[0]

            print(f"\nChecking: {company}")
            print(f"Using title: {job_title}")

            repeat_input = {
                "job_title": job_title,
                "location": "",
                "jobs_entries": 15,
                "company_names": [company],
                "start_jobs": 0,
            }

            run = client.actor(
                "JkfTWxtpgfvcRQn3p"
            ).call(run_input=repeat_input)

            items = list(
                client.dataset(
                    run.default_dataset_id
                ).iterate_items()
            )

            print(f"Found {len(items)} related jobs")

            titles = [
                item.get("job_title") or
                item.get("jobTitle") or ""
                for item in items
            ]

            company_job_titles[company] = titles

        except Exception as e:

            print(f"\nERROR FOR COMPANY: {company}")

            traceback.print_exc()

            company_job_titles[company] = []

    # ── Calculate repeatability score ────────────────────────
    for row in extracted:

        company = row.get("companyName")

        normalized_title = normalize(
            row.get("jobTitle") or ""
        )

        keywords = [
            w for w in normalized_title.split()
            if w not in STOP_WORDS and len(w) > 2
        ]

        titles_list = company_job_titles.get(company, [])

        count = sum(
            1 for t in titles_list
            if any(
                kw in normalize(t)
                for kw in keywords
            )
        )

        row["Repeatability"] = count

        print(
            f"{company} | "
            f"{row.get('jobTitle')} | "
            f"Score: {count}"
        )

    print("\nRepeatability complete")

    return extracted