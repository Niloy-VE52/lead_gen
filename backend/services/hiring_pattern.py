def detect_hiring_pattern(job):

    repeatability = job.get(
        "Repeatability",
        0
    )

    pattern = {
        "type": "Single Post",
        "passed": False
    }

    if repeatability >= 3:

        pattern["type"] = "Simultaneous"

        pattern["passed"] = True

    job["hiringPattern"] = pattern

    return job