from services.file_storage import (
    save_raw_leads
)

def export_leads(jobs):

    raw = []
    validated = []
    hold = []
    rejected = []

    for job in jobs:

        if job["decision"] == "KEEP":
            validated.append(job)

        elif job["decision"] == "HOLD":
            hold.append(job)

        else:
            rejected.append(job)

        raw.append(job)

    return {
        "raw": raw,
        "validated": validated,
        "hold": hold,
        "rejected": rejected,
        "file": save_raw_leads(raw)
    }