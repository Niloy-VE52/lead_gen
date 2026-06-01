from config import (
    AUTO_REJECT_INDUSTRIES,
    BLOCKED_ROLES,
)

def evaluate_leads(leads):

    approved = []
    hold = []
    rejected = []

    for lead in leads:

        score = 0
        decision = "HOLD"
        priority = "LOW"

        company = (
            lead.get("companyName", "")
            .lower()
        )

        title = (
            lead.get("jobTitle", "")
            .lower()
        )

        repeatability = (
            lead.get("Repeatability", 0)
        )

        rejection_reason = None

        # ------------------------
        # AUTO REJECT INDUSTRY
        # ------------------------

        if any(
            word in company
            for word in AUTO_REJECT_INDUSTRIES
        ):

            decision = "REJECT"
            rejection_reason = (
                "Blocked industry"
            )

        # ------------------------
        # BLOCKED ROLE
        # ------------------------

        elif any(
            word in title
            for word in BLOCKED_ROLES
        ):

            decision = "REJECT"
            rejection_reason = (
                "Blocked role"
            )

        else:

            # ------------------------
            # REPEATABILITY SCORE
            # ------------------------

            if repeatability >= 10:
                score += 3

            elif repeatability >= 5:
                score += 2

            elif repeatability >= 1:
                score += 1

            # ------------------------
            # DECISION
            # ------------------------

            if score >= 3:

                decision = "APPROVED"
                priority = "HIGH"

                approved.append(lead)

            elif score >= 2:

                decision = "HOLD"
                priority = "MEDIUM"

                hold.append(lead)

            else:

                decision = "REJECT"
                rejection_reason = (
                    "Low repeatability"
                )

        if decision == "REJECT":
            rejected.append(lead)

        lead["score"] = score
        lead["decision"] = decision
        lead["priority"] = priority
        lead["rejectionReason"] = (
            rejection_reason
        )

    return {
        "approved": approved,
        "hold": hold,
        "rejected": rejected,
        "all": leads,
    }