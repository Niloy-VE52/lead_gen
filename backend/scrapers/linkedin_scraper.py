from apify_client import ApifyClient
from utils.helpers import extract_real_url

from dotenv import load_dotenv
from pathlib import Path

import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

LINKEDIN_ACTOR = "Wnbk97HLf3dKIZ8ja"

def scrape_linkedin_jobs(config):

    token = os.getenv("APIFY_KEY")

    if not token:
        raise Exception("APIFY_KEY not found")

    client = ApifyClient(token)

    keywords = config.get("keywords", [])

    if isinstance(keywords, str):
        keywords = [keywords]

    run_input = {
        "startUrls": [],
        "keyword": keywords,
        "location": config.get("location", ""),
        "publishedAt": config.get("publishedAt", "r86400"),
        "experienceLevel": config.get("experienceLevel", []),
        "workType": config.get("workType", []),
        "maxItems": config.get("maxItems", 20),
        "saveOnlyUniqueItems": True,
        "cleanDescription": True,
        "enrichCompanyData": True,
}

    print("\n========== LINKEDIN SCRAPER ==========")
    print(run_input)
    print(type(run_input["keyword"]))

    run = client.actor(
        LINKEDIN_ACTOR
    ).call(
        run_input=run_input
    )

    items = list(
        client.dataset(
            run.default_dataset_id
        ).iterate_items()
    )
    print(f"Found {len(items)} jobs")

    leads = []

    for item in items:
        
        lead = {

            # V7 Raw Lead Fields

            "source": "LinkedIn",

            "companyName":
                item.get("companyName", ""),

            "jobTitle":
                item.get("jobTitle", ""),

            "companyEmployeeCount":
                item.get(
                    "companyEmployeeCount",
                    0
                ),

            "sector":
                item.get(
                    "sector",
                    ""
                ),

            "experienceLevel":
                item.get(
                    "experienceLevel",
                    ""
                ),

            "workType":
                item.get(
                    "workType",
                    ""
                ),

            "companyDescription":
                item.get(
                    "companyDescription",
                    ""
                ),

            "jobUrl":
                item.get("jobUrl", ""),

            "companyUrl":
                item.get("companyUrl", ""),

            "companyWebsite":
                extract_real_url(
                    item.get(
                        "companyWebsite",
                        ""
                    )
                ),

            "location":
                item.get("location", ""),

            "publishedDate":
                item.get("publishedDate", ""),

            "jobDescription":
                item.get(
                    "jobDescription",
                    ""
                ),

            # placeholders for validation

            "status":
                "Pending Validation",

            "validator":
                None,

            "score":
                None,

            "priority":
                None,

            "decision":
                None,

            "rejectionReason":
                None,
        }

        leads.append(lead)

    return leads