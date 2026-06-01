def score_lead(job):

    score = 0

    breakdown = {}

    # Execution Signal

    title = (
        job.get(
            "jobTitle",
            ""
        )
        .lower()
    )

    execution = 0

    if any(
        role in title
        for role in [
            "support",
            "qa",
            "implementation",
            "operations"
        ]
    ):
        execution = 3

    breakdown["executionSignal"] = execution

    score += execution

    # Hiring Intent

    repeatability = job.get(
        "Repeatability",
        0
    )

    hiring = 0

    if repeatability >= 3:
        hiring = 2

    breakdown["hiringIntent"] = hiring

    score += hiring

    # Remote

    remote = 0

    work_type = str(
        job.get(
            "workType",
            ""
        )
    ).lower()

    if "remote" in work_type:
        remote = 2

    breakdown["remoteReadiness"] = remote

    score += remote

    # Buying Trigger

    trigger = 0

    if job.get(
        "workloadSignal",
        {}
    ).get("passed"):
        trigger = 2

    score += trigger

    breakdown["buyingTrigger"] = trigger

    # Enrichment

    enrichment = 0

    if job.get(
        "enrichment",
        {}
    ).get("painKeywordsFound"):
        enrichment = 2

    score += enrichment

    breakdown["enrichmentConfidence"] = enrichment

    job["score"] = score

    job["scoreBreakdown"] = breakdown

    return job