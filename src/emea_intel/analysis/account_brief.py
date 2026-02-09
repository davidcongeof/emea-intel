"""Generate account intelligence briefs using Claude or cached data."""

import json

from rich.console import Console

from emea_intel.analysis.claude_client import call_claude_json
from emea_intel.analysis.prompts import ACCOUNT_BRIEF_PROMPT
from emea_intel.db.repositories import CompanyRepo, SignalRepo, CompetitiveMentionRepo
from emea_intel.db.cached_briefs import CACHED_BRIEFS
from emea_intel.constants import EMEA_COUNTRIES, INDUSTRY_VERTICALS

console = Console()


def _normalize_lookup(name: str) -> str:
    """Normalize company name for cache lookup."""
    return name.lower().strip().replace(" plc", "").replace(" sa", "").replace(" se", "").replace(" ag", "").replace(" asa", "").replace(" holdings", "").replace(" holding", "").strip()


def generate_brief(company_name: str, live: bool = False) -> dict | None:
    """Generate an account brief for a company.

    Checks cache first, then tries Claude API if --live is set,
    then falls back to offline generation.

    Args:
        company_name: Company name to generate brief for
        live: If True, force a live Claude API call (ignores cache)

    Returns:
        Account brief dict or None if failed
    """
    company = CompanyRepo.get_by_name(company_name)
    if not company:
        console.print(f"[red]Company '{company_name}' not found in database.[/red]")
        return None

    # Check cache first (unless --live is set)
    if not live:
        cache_key = _normalize_lookup(company_name)
        if cache_key in CACHED_BRIEFS:
            console.print(f"[blue]Loading cached intelligence brief for {company['name']}...[/blue]")
            return CACHED_BRIEFS[cache_key]

    signals = SignalRepo.for_company(company["id"])
    mentions = CompetitiveMentionRepo.for_company(company["id"])

    if live:
        # Build company profile string
        country_name = EMEA_COUNTRIES.get(company["country"], company["country"])
        industry_name = INDUSTRY_VERTICALS.get(company["industry"], company["industry"])

        profile_parts = [
            f"Name: {company['name']}",
            f"Industry: {industry_name}",
            f"Country: {country_name}",
            f"Size: {company.get('size_category', 'unknown')}",
            f"Employees: {company.get('employee_count', 'unknown')}",
        ]
        if company.get('fortune_global'):
            profile_parts.append(f"Fortune Global 500: #{company['fortune_global']}")
        profile_parts.append(f"Description: {company.get('description', 'N/A')}")
        profile = "\n".join(profile_parts)

        # Format signals
        signals_text = "\n".join(
            f"- [{s.get('published_date', 'N/A')}] ({s['signal_type']}) {s['title']}: {s.get('description', '')}"
            for s in signals[:15]
        ) or "No signals detected yet."

        # Format competitive mentions
        competitive_text = "\n".join(
            f"- {m['vendor']}: {m.get('mention_context', 'N/A')} (sentiment: {m.get('sentiment', 'neutral')})"
            for m in mentions[:10]
        ) or "No competitive vendor mentions detected."

        prompt = ACCOUNT_BRIEF_PROMPT.format(
            company_name=company["name"],
            company_profile=profile,
            signals=signals_text,
            competitive=competitive_text,
        )

        console.print(f"[blue]Generating live account brief for {company['name']} via Claude API...[/blue]")
        result = call_claude_json(prompt, max_tokens=3000)

        if result:
            return result
        console.print("[yellow]Claude API unavailable. Falling back to offline brief...[/yellow]")

    # Offline fallback
    console.print(f"[blue]Generating offline brief for {company['name']}...[/blue]")
    return _offline_brief(company, signals, mentions)


def _offline_brief(company: dict, signals: list[dict], mentions: list[dict]) -> dict:
    """Generate a basic brief without Claude API (fallback)."""
    country_name = EMEA_COUNTRIES.get(company["country"], company["country"])
    industry_name = INDUSTRY_VERTICALS.get(company["industry"], company["industry"])

    signal_types = set(s["signal_type"] for s in signals)
    vendors = set(m["vendor"] for m in mentions)

    return {
        "company_name": company["name"],
        "industry_context": f"{company['name']} operates in {industry_name} sector, headquartered in {country_name}. {company.get('description', '')}",
        "ai_adoption_summary": f"Based on {len(signals)} detected signals across {len(signal_types)} categories, "
            f"this company shows {'active' if len(signals) >= 3 else 'early'} AI adoption.",
        "key_signals": [s["title"] for s in signals[:5]],
        "potential_use_cases": [
            "Document analysis and processing with Claude",
            "Internal knowledge management and search",
            "Customer-facing AI assistants",
        ],
        "talking_points": [
            f"Reference their recent {signals[0]['signal_type'].replace('_', ' ')} activity" if signals else "Discuss industry AI trends",
            f"Explore how Claude could complement their existing AI stack",
            f"Discuss enterprise-grade safety and reliability requirements",
        ],
        "competitive_landscape": f"Detected mentions of: {', '.join(vendors) if vendors else 'No vendor mentions found'}. "
            "Opportunity to position Anthropic's safety-first approach.",
        "recommended_approach": "Start with a technical evaluation targeting their AI/digital transformation team. "
            "Lead with Claude's strengths in safety, accuracy, and enterprise features.",
        "risk_factors": [
            "May have existing vendor commitments",
            "Budget cycles and procurement timelines",
            "Internal AI team may prefer open-source solutions",
        ],
    }
