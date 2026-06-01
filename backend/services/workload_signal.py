def detect_workload_signal(job):

    description = (
        job.get(
            "jobDescription",
            ""
        )
        .lower()
    )

    signals = [

        "ticket volume",

        "expanding customer base",

        "inbound volume",

        "new clients",

        "scale",

        "growing demand",

        "customer growth",

        "onboarding"
    ]

    matched = [

        signal

        for signal in signals

        if signal in description
    ]

    workload = {

        "passed": len(matched) > 0,

        "signals": matched,

        "source": "jobDescription"
    }

    job["workloadSignal"] = workload

    return job