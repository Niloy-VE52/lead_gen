import requests
import os

ACTOR_URL = (
    "https://api.apify.com/v2/acts/"
    "getdataforme~glassdoor-reviews-scraper/"
    "run-sync-get-dataset-items"
)

def fetch_reviews(company_name, limit=5):
    try:
        payload = {
            "Keyword": company_name,
            "ItemLimit": limit
        }

        r = requests.post(
            ACTOR_URL,
            params={
                "token": os.getenv("APIFY_KEY")
            },
            json=payload,
            timeout=60
        )

        r.raise_for_status()

        reviews = r.json()

        if not reviews:
            return []

        reviews = sorted(
            reviews,
            key=lambda x: x.get(
                "review_date_time", ""
            ),
            reverse=True
        )[:limit]

        return reviews

    except Exception as e:
        print(e)
        return []