"""Offline signal scorer - ranks companies by AI adoption signals. No LLM required."""

from datetime import datetime, timedelta

from rich.console import Console

from emea_intel.db.repositories import (
    CompanyRepo, SignalRepo, CompetitiveMentionRepo, ProspectScoreRepo,
)
from emea_intel.db.connection import get_connection

console = Console()

# Scoring weights (tune these for different prioritization strategies)
WEIGHTS = {
    "signal_count": 0.25,      # More signals = more active
    "recency": 0.25,           # Recent signals matter more
    "signal_diversity": 0.15,  # Diverse signal types = deeper adoption
    "confidence": 0.15,        # Higher confidence signals matter more
    "competitive": 0.10,       # Competitive vendor engagement
    "company_size": 0.10,      # Larger companies = bigger deals
}


def _recency_score(signals: list[dict]) -> float:
    """Score based on how recent the signals are. 0-100."""
    if not signals:
        return 0.0
    now = datetime.now()
    scores = []
    for s in signals:
        pub = s.get("published_date")
        if not pub:
            scores.append(20.0)
            continue
        try:
            # Handle various date formats
            date_str = str(pub)[:10]
            pub_date = datetime.strptime(date_str, "%Y-%m-%d")
            days_ago = (now - pub_date).days
            if days_ago <= 30:
                scores.append(100.0)
            elif days_ago <= 90:
                scores.append(70.0)
            elif days_ago <= 180:
                scores.append(40.0)
            else:
                scores.append(10.0)
        except (ValueError, TypeError):
            scores.append(20.0)
    return sum(scores) / len(scores) if scores else 0.0


def _diversity_score(signals: list[dict]) -> float:
    """Score based on variety of signal types. 0-100."""
    if not signals:
        return 0.0
    types = set(s.get("signal_type") for s in signals)
    # Max possible types is ~9
    return min(100.0, (len(types) / 5.0) * 100)


def _confidence_score(signals: list[dict]) -> float:
    """Average confidence across signals. 0-100."""
    if not signals:
        return 0.0
    confs = [s.get("confidence", 0.5) for s in signals]
    return (sum(confs) / len(confs)) * 100


def _size_score(company: dict) -> float:
    """Score based on company size (bigger = more revenue potential). 0-100."""
    size = company.get("size_category", "")
    fortune = company.get("fortune_global")
    if fortune and fortune <= 100:
        return 100.0
    elif fortune and fortune <= 500:
        return 80.0
    elif size == "enterprise":
        return 60.0
    elif size == "mid_market":
        return 40.0
    elif size == "growth":
        return 30.0
    return 20.0


def score_company(company_id: int) -> dict:
    """Calculate composite AI adoption score for a company.

    Returns dict with overall_score and component scores.
    """
    signals = SignalRepo.for_company(company_id)
    mentions = CompetitiveMentionRepo.for_company(company_id)

    with get_connection() as conn:
        row = conn.execute("SELECT * FROM companies WHERE id = ?", (company_id,)).fetchone()
        company = dict(row) if row else {}

    # Component scores (0-100 each)
    signal_count_score = min(100.0, (len(signals) / 10.0) * 100)
    recency = _recency_score(signals)
    diversity = _diversity_score(signals)
    confidence = _confidence_score(signals)
    competitive = min(100.0, (len(mentions) / 5.0) * 100)
    size = _size_score(company)

    # Weighted composite
    overall = (
        WEIGHTS["signal_count"] * signal_count_score +
        WEIGHTS["recency"] * recency +
        WEIGHTS["signal_diversity"] * diversity +
        WEIGHTS["confidence"] * confidence +
        WEIGHTS["competitive"] * competitive +
        WEIGHTS["company_size"] * size
    )

    return {
        "overall_score": round(overall, 1),
        "signal_count": len(signals),
        "recency_score": round(recency, 1),
        "intensity_score": round(signal_count_score, 1),
        "relevance_score": round(confidence, 1),
        "competitive_score": round(competitive, 1),
    }


def score_all_companies(
    country: str | None = None,
    industry: str | None = None,
) -> list[dict]:
    """Score all companies and store results. Returns ranked list."""
    companies = CompanyRepo.search(country=country, industry=industry)

    results = []
    for c in companies:
        scores = score_company(c["id"])
        ProspectScoreRepo.upsert(c["id"], scores)
        results.append({"name": c["name"], "country": c["country"], "industry": c["industry"], **scores})

    results.sort(key=lambda x: x["overall_score"], reverse=True)
    return results
