import json
from pathlib import Path
from datetime import datetime

OUTPUT_DIR = Path("output")

OUTPUT_DIR.mkdir(
    exist_ok=True
)

def save_raw_leads(leads):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        OUTPUT_DIR /
        f"raw_leads_{timestamp}.json"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            leads,
            f,
            indent=2,
            ensure_ascii=False
        )

    return str(filename)