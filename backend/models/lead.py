from dataclasses import dataclass, field


@dataclass
class Lead:

    # ======================
    # Raw Lead Fields
    # ======================

    source: str
    companyName: str
    companyUrl: str
    jobTitle: str
    jobUrl: str
    postingDate: str
    repost: bool
    notes: str
    location: str
    workType: str
    jobDescription: str
    repeatability: int = 0

    # ======================
    # Enrichment
    # ======================

    companySize: int | None = None
    industry: str | None = None
    foundedYear: int | None = None
    growthTrend: str | None = None
    fundingStage: str | None = None
    lastFundingDate: str | None = None
    totalFunding: str | None = None
    glassdoorRating: float | None = None
    painKeywordsFound: bool = False


    # ======================
    # Validation
    # ======================

    hiringPattern: str | None = None
    workloadSignal: str | None = None

    # ======================
    # V7 Scoring
    # ======================

    executionSignal: int = 0
    hiringIntent: int = 0
    companyFit: int = 0
    remoteReadiness: int = 0
    buyingTrigger: int = 0
    repostBonus: int = 0
    enrichmentConfidence: int = 0
    totalScore: int = 0

    # ======================
    # Decision
    # ======================

    score: int = 0
    decision: str = ""
    priority: str = ""
    rejectionReason: str = ""