from apify_client import ApifyClient
from utils.helpers import extract_real_url

from dotenv import load_dotenv
from pathlib import Path

import os

# ── Load .env ────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

print("TOKEN INSIDE SCRAPER:", os.getenv("APIFY_KEY"))

FIELDS = [
    "jobId",
    "jobTitle",
    "jobUrl",
    "jobDescription",
    "companyName",
    "location",
    "publishedAt",
    "publishedDate",
    "contractType",
    "experienceLevel",
    "workType",
    "sector",
    "searchString",
    "companyEmployeeCount",
    "companyUrl",
    "companyWebsite",
]

def scrape_linkedin_jobs(config):

    # ── Get token ─────────────────────────────────────────────
    token = os.getenv("APIFY_KEY")

    if not token:
        raise Exception("APIFY_KEY not found in environment")

    print("\nAPIFY TOKEN FOUND")

    # ── Init client ───────────────────────────────────────────
    client = ApifyClient(token)

    # ── Build actor input ─────────────────────────────────────
    run_input = {
        "startUrls": [],
        "keyword": config.get("keywords", []),
        "location": config.get("location", ""),
        "distance": "",
        "publishedAt": config.get("publishedAt", ""),
        "jobType": [],
        "experienceLevel": config.get("experienceLevel", []),
        "workType": config.get("workType", []),
        "salaryBase": "",
        "maxItems": config.get("maxItems", 10),
        "saveOnlyUniqueItems": False,
        "cleanDescription": True,
        "enrichCompanyData": True,
    }

    print("\n========== LINKEDIN SCRAPER ==========")
    print("RUN INPUT:")
    print(run_input)

    # ── Run actor ─────────────────────────────────────────────
    run = client.actor(
        "Wnbk97HLf3dKIZ8ja"
    ).call(
        run_input=run_input
    )

    print("\nACTOR RUN COMPLETE")
    print("Dataset ID:", run.default_dataset_id)

    # ── Fetch results ─────────────────────────────────────────
    raw_results = list(
        client.dataset(
            run.default_dataset_id
        ).iterate_items()
    )

    print(f"\nRAW RESULTS COUNT: {len(raw_results)}")

    if raw_results:
        print("\nFIRST RESULT:")
        print(raw_results[0])

    # ── Extract required fields ───────────────────────────────
    extracted = []

    for item in raw_results:

        row = {
            field: item.get(field, "")
            for field in FIELDS
        }

        # ── Clean LinkedIn redirect URLs ──────────────────────
        row["companyWebsite"] = extract_real_url(
            row.get("companyWebsite", "")
        )

        extracted.append(row)

    print(f"\nSCRAPED {len(extracted)} JOBS")
    print("======================================\n")

    return extracted