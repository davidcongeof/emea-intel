"""Data collection commands: news, rss."""

from typing import Optional

import typer
from rich.console import Console

from emea_intel.db.repositories import CompanyRepo, SignalRepo

console = Console()
collect_app = typer.Typer(help="Collect data from external sources")


@collect_app.command()
def news(
    query: str = typer.Option("artificial intelligence", "--query", "-q", help="Search keywords"),
    country: Optional[str] = typer.Option(None, "--country", "-c", help="Country code (GB, DE, FR...)"),
    industry: Optional[str] = typer.Option(None, "--industry", "-i", help="Filter by industry"),
    days_back: int = typer.Option(90, "--days-back", "-d", help="How far back to search"),
    max_results: int = typer.Option(50, "--max", "-m", help="Max articles to fetch"),
):
    """Collect news articles from GDELT about AI adoption."""
    from emea_intel.collectors.gdelt import GDELTCollector

    collector = GDELTCollector()

    # Get companies to match against
    companies = CompanyRepo.search(country=country, industry=industry)
    company_names = {c["name"].lower(): c["id"] for c in companies}

    console.print(f"[blue]Fetching GDELT articles for '{query}'...[/blue]")

    articles = list(collector.collect(query=query, country=country, max_records=max_results, days_back=days_back))
    console.print(f"[blue]Found {len(articles)} articles, matching to companies...[/blue]")

    matched = 0
    for article in articles:
        title_lower = article.get("title", "").lower()

        # Match article to known companies
        for cname, cid in company_names.items():
            # Simple matching: check if company name appears in title
            name_parts = cname.split()
            primary_name = name_parts[0] if name_parts else cname
            if len(primary_name) < 3:
                continue
            if primary_name in title_lower:
                signal = {
                    "company_id": cid,
                    "signal_type": "ai_initiative",
                    "title": article["title"][:200],
                    "description": article.get("description", ""),
                    "source_url": article.get("source_url", ""),
                    "source_type": "gdelt",
                    "published_date": article.get("published_date"),
                    "confidence": 0.6,
                    "relevance_score": 0.5,
                    "raw_text": article.get("title", ""),
                }
                SignalRepo.insert(signal)
                matched += 1
                break

    console.print(f"[green]Collected {len(articles)} articles, matched {matched} to known companies[/green]")


@collect_app.command()
def rss(
    query: str = typer.Option("AI artificial intelligence", "--query", "-q", help="Filter keywords"),
    category: Optional[str] = typer.Option(None, "--category", help="Feed category: energy, tech, general"),
):
    """Collect articles from curated RSS feeds."""
    from emea_intel.collectors.rss import RSSCollector

    collector = RSSCollector()
    companies = CompanyRepo.search()
    company_names = {c["name"].lower(): c["id"] for c in companies}

    console.print("[blue]Polling RSS feeds...[/blue]")

    articles = list(collector.collect(query=query, category=category))
    console.print(f"[blue]Found {len(articles)} articles, matching...[/blue]")

    matched = 0
    for article in articles:
        text = f"{article.get('title', '')} {article.get('description', '')}".lower()

        for cname, cid in company_names.items():
            name_parts = cname.split()
            primary_name = name_parts[0] if name_parts else cname
            if len(primary_name) < 3:
                continue
            if primary_name in text:
                signal = {
                    "company_id": cid,
                    "signal_type": "ai_initiative",
                    "title": article["title"][:200],
                    "description": article.get("description", "")[:500],
                    "source_url": article.get("source_url", ""),
                    "source_type": "rss",
                    "published_date": article.get("published_date"),
                    "confidence": 0.5,
                    "relevance_score": 0.4,
                    "raw_text": article.get("title", ""),
                }
                SignalRepo.insert(signal)
                matched += 1
                break

    console.print(f"[green]Collected {len(articles)} RSS articles, matched {matched} to known companies[/green]")


@collect_app.command()
def status():
    """Show data collection status."""
    from emea_intel.output.tables import stats_panel
    from emea_intel.db.repositories import CompanyRepo, SignalRepo, CompetitiveMentionRepo

    stats = {
        "Companies": CompanyRepo.count(),
        "Total Signals": SignalRepo.count(),
        "Competitive Mentions": CompetitiveMentionRepo.count(),
    }

    # Count by source
    from emea_intel.db.connection import get_connection
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT source_type, COUNT(*) as cnt FROM signals GROUP BY source_type ORDER BY cnt DESC"
        ).fetchall()
        for r in rows:
            stats[f"  Signals ({r['source_type']})"] = r["cnt"]

    stats_panel(stats)
