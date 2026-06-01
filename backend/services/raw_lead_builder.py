from datetime import datetime

def build_raw_leads(jobs):

    leads = []

    for job in jobs:

        lead = {

            "dateFound":
                datetime.now().strftime(
                    "%Y-%m-%d"
                ),

            "collectorName":
                "System",

            "source":
                job.get(
                    "source",
                    "LinkedIn"
                ),

            "companyName":
                job.get(
                    "companyName",
                    ""
                ),

            "jobTitle":
                job.get(
                    "jobTitle",
                    ""
                ),

            "jobUrl":
                job.get(
                    "jobUrl",
                    ""
                ),

            "companyUrl":
                job.get(
                    "companyWebsite",
                    ""
                ),

            "numberOfSameRoles":
                job.get(
                    "Repeatability",
                    0
                ),

            "postingDate":
                job.get(
                    "publishedDate",
                    ""
                ),

            "repost":
                False,

            "notes":
                "",

            "status":
                "Pending Validation"
        }

        leads.append(lead)

    return leads