"""Search commands: companies, signals."""

from typing import Optional

import typer
from rich.console import Console

from emea_intel.db.repositories import CompanyRepo, SignalRepo
from emea_intel.output.tables import company_table, signal_table

console = Console()
search_app = typer.Typer(help="Search companies, signals, and jobs")


@search_app.command()
def companies(
    country: Optional[str] = typer.Option(None, "--country", "-c", help="Country code (GB, DE, FR...)"),
    industry: Optional[str] = typer.Option(None, "--industry", "-i", help="Industry vertical"),
    name: Optional[str] = typer.Option(None, "--name", "-n", help="Company name (partial match)"),
    min_score: Optional[float] = typer.Option(None, "--min-score", help="Minimum AI adoption score"),
):
    """Search companies by country, industry, or name."""
    results = CompanyRepo.search(country=country, industry=industry, name=name, min_score=min_score)
    if not results:
        console.print("[yellow]No companies found matching criteria.[/yellow]")
        return

    title = "Companies"
    filters = []
    if country:
        filters.append(f"Country={country.upper()}")
    if industry:
        filters.append(f"Industry={industry}")
    if filters:
        title += f" ({', '.join(filters)})"

    company_table(results, title=title)


@search_app.command()
def signals(
    company: Optional[str] = typer.Option(None, "--company", help="Company name"),
    signal_type: Optional[str] = typer.Option(None, "--type", "-t", help="Signal type"),
    days_back: Optional[int] = typer.Option(None, "--days-back", "-d", help="Signals from last N days"),
    limit: int = typer.Option(50, "--limit", "-l", help="Max results"),
):
    """Search AI adoption signals."""
    company_id = None
    if company:
        c = CompanyRepo.get_by_name(company)
        if not c:
            console.print(f"[red]Company '{company}' not found.[/red]")
            return
        company_id = c["id"]

    results = SignalRepo.search(
        company_id=company_id, signal_type=signal_type,
        days_back=days_back, limit=limit,
    )
    if not results:
        console.print("[yellow]No signals found matching criteria.[/yellow]")
        return

    signal_table(results)
