from config import (
    MIN_TARGET_SIZE,
    MAX_TARGET_SIZE,
    ALLOWED_INDUSTRIES
)

def enrich_company(job):

    enrichment = {

        "companySize": None,
        "industry": None,
        "foundedYear": None,

        "fundingStage": None,
        "lastFundingDate": None,
        "totalFunding": None,

        "glassdoorRating": None,
        "painKeywordsFound": False,

        "growthTrend": None,

        "enrichmentComplete": False,
    }

    reviews = job.get("reviews", [])

    employee_count = job.get("companyEmployeeCount") or 0

    print(
        "COMPANY:",
        job.get("companyName")
    )

    print(
        "EMPLOYEE COUNT:",
        job.get("companyEmployeeCount")
    )

    size_match = (
        MIN_TARGET_SIZE
        <= employee_count
        <= MAX_TARGET_SIZE
    )

    enrichment["companySize"] = (
        employee_count
    )

    enrichment["sizeMatch"] = (
        size_match
    )

    if reviews:

        enrichment["painKeywordsFound"] = any(

            keyword in str(reviews).lower()

            for keyword in [
                "understaffed",
                "burnout",
                "too much work",
                "overworked",
                "need more people",
                "overwhelmed"
            ]
        )

    job["enrichment"] = enrichment

    return job