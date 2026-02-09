"""Analysis commands: prospects, brief, compare, competitive."""

from typing import Optional

import typer
from rich.console import Console

console = Console()
analyze_app = typer.Typer(help="Analyze AI adoption signals and generate intelligence")


@analyze_app.command()
def prospects(
    country: Optional[str] = typer.Option(None, "--country", "-c", help="Country code (GB, DE, FR...)"),
    industry: Optional[str] = typer.Option(None, "--industry", "-i", help="Industry vertical"),
    top_n: int = typer.Option(20, "--top-n", "-n", help="Number of top prospects"),
):
    """Generate ranked prospect list by AI adoption score."""
    from emea_intel.analysis.signal_scorer import score_all_companies
    from emea_intel.output.tables import prospect_table

    console.print("[blue]Scoring companies...[/blue]")
    results = score_all_companies(country=country, industry=industry)

    if not results:
        console.print("[yellow]No companies found matching criteria.[/yellow]")
        return

    title = "EMEA AI Adoption Prospects"
    filters = []
    if country:
        from emea_intel.constants import EMEA_COUNTRIES
        filters.append(EMEA_COUNTRIES.get(country.upper(), country))
    if industry:
        from emea_intel.constants import INDUSTRY_VERTICALS
        filters.append(INDUSTRY_VERTICALS.get(industry, industry))
    if filters:
        title += f" - {', '.join(filters)}"

    prospect_table(results[:top_n], title=title)


@analyze_app.command()
def brief(
    company_name: str = typer.Argument(help="Company name to generate brief for"),
    live: bool = typer.Option(False, "--live", help="Force live Claude API call (requires ANTHROPIC_API_KEY)"),
):
    """Generate account intelligence brief for a company."""
    from emea_intel.analysis.account_brief import generate_brief
    from emea_intel.output.panels import account_brief_panel

    result = generate_brief(company_name, live=live)
    if result:
        account_brief_panel(result)


@analyze_app.command()
def compare(
    countries: Optional[str] = typer.Option(None, "--countries", help="Comma-separated country codes (e.g. GB,DE)"),
    industries: Optional[str] = typer.Option(None, "--industries", help="Comma-separated industries"),
):
    """Compare AI adoption across geographies or industries."""
    from emea_intel.analysis.comparator import compare_segments
    from emea_intel.output.tables import comparison_table

    if not countries and not industries:
        console.print("[red]Specify --countries or --industries to compare.[/red]")
        raise typer.Exit(1)

    if countries:
        segments = [c.strip().upper() for c in countries.split(",")]
        data = compare_segments(segments, segment_type="country")
        comparison_table(data, title="AI Adoption: Country Comparison")
    elif industries:
        segments = [i.strip().lower() for i in industries.split(",")]
        data = compare_segments(segments, segment_type="industry")
        comparison_table(data, title="AI Adoption: Industry Comparison")


@analyze_app.command()
def competitive(
    vendor: Optional[str] = typer.Option(None, "--vendor", "-v", help="Filter by vendor (anthropic, openai, etc.)"),
    country: Optional[str] = typer.Option(None, "--country", "-c", help="Country code"),
):
    """Show competitive vendor intelligence."""
    from emea_intel.db.connection import get_connection
    from rich.table import Table
    from rich.text import Text

    query = """
        SELECT cm.vendor,
               COUNT(*) as mention_count,
               c.name as company_name,
               cm.sentiment,
               cm.mention_context
        FROM competitive_mentions cm
        JOIN companies c ON c.id = cm.company_id
    """
    conditions = []
    params = []
    if vendor:
        conditions.append("cm.vendor = ?")
        params.append(vendor.lower())
    if country:
        conditions.append("c.country = ?")
        params.append(country.upper())
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " GROUP BY cm.vendor, c.id ORDER BY cm.vendor, mention_count DESC"

    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()

    if not rows:
        console.print("[yellow]No competitive mentions found.[/yellow]")
        return

    table = Table(title="Competitive Vendor Intelligence", show_lines=False, padding=(0, 1))
    table.add_column("Vendor", style="bold", width=15)
    table.add_column("Company", min_width=18)
    table.add_column("Mentions", justify="right", width=9)
    table.add_column("Sentiment", width=10)
    table.add_column("Context", min_width=30)

    for r in rows:
        sentiment = r["sentiment"] or "neutral"
        color = {"positive": "green", "neutral": "yellow", "negative": "red"}.get(sentiment, "white")
        table.add_row(
            r["vendor"].replace("_", " ").title(),
            r["company_name"],
            str(r["mention_count"]),
            Text(sentiment, style=color),
            (r["mention_context"] or "")[:60],
        )

    console.print(table)
