def assign_decision(job):

    size_match = (
        job.get("enrichment", {})
        .get("sizeMatch", True)
    )

    if not size_match:

        job["decision"] = "REJECT"

        job["priority"] = None

        job["rejectionReason"] = (
            "Company size outside target range (50-2000 employees)"
        )

    score = job.get(
        "score",
        0
    )

    if score >= 13:

        job["decision"] = "KEEP"

        job["priority"] = "HIGH"

    elif score >= 9:

        job["decision"] = "KEEP"

        job["priority"] = "MEDIUM"

    elif score >= 6:

        job["decision"] = "HOLD"

        job["priority"] = "MONITOR"

    else:

        job["decision"] = "REJECT"

        job["priority"] = None

    return job