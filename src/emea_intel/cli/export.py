"""Export commands: CSV for CRM import."""

from typing import Optional

import typer
from rich.console import Console

console = Console()
export_app = typer.Typer(help="Export data for CRM import")


@export_app.command()
def csv(
    output: str = typer.Option("emea_prospects.csv", "--output", "-o", help="Output file path"),
    format: str = typer.Option("generic", "--format", "-f", help="CRM format: generic, salesforce, hubspot"),
    country: Optional[str] = typer.Option(None, "--country", "-c", help="Filter by country"),
    industry: Optional[str] = typer.Option(None, "--industry", "-i", help="Filter by industry"),
    top_n: int = typer.Option(50, "--top-n", "-n", help="Max prospects to export"),
):
    """Export ranked prospects to CSV for CRM import."""
    from emea_intel.analysis.signal_scorer import score_all_companies
    from emea_intel.output.csv_export import export_prospects_csv
    from emea_intel.db.repositories import CompanyRepo

    # Score and rank
    console.print("[blue]Scoring companies...[/blue]")
    results = score_all_companies(country=country, industry=industry)

    if not results:
        console.print("[yellow]No companies found.[/yellow]")
        return

    # Enrich with domain from company data
    for r in results:
        company = CompanyRepo.get_by_name(r["name"])
        if company:
            r["domain"] = company.get("domain", "")

    export_prospects_csv(results[:top_n], output_path=output, format=format)
