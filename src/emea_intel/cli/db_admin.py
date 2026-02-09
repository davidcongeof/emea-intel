"""Database administration commands: init, seed, stats, reset."""

import typer
from rich.console import Console

from emea_intel.db.connection import init_db, get_connection, get_db_path
from emea_intel.db.repositories import CompanyRepo, SignalRepo, CompetitiveMentionRepo
from emea_intel.db.seed_data import SEED_COMPANIES, SEED_SIGNALS, SEED_COMPETITIVE
from emea_intel.output.tables import stats_panel

console = Console()
db_app = typer.Typer(help="Database management commands")


@db_app.command()
def init():
    """Initialize the database and create tables."""
    init_db()
    console.print(f"[green]Database initialized at {get_db_path()}[/green]")


@db_app.command()
def seed():
    """Load seed data: 20 EMEA companies + sample signals."""
    init_db()

    company_count = 0
    company_id_map = {}
    for c in SEED_COMPANIES:
        cid = CompanyRepo.upsert(c)
        company_id_map[c["name"]] = cid
        company_count += 1

    signal_count = 0
    for s in SEED_SIGNALS:
        company_name = s.pop("company")
        cid = company_id_map.get(company_name)
        if cid:
            s["company_id"] = cid
            SignalRepo.insert(s)
            signal_count += 1

    mention_count = 0
    for m in SEED_COMPETITIVE:
        company_name = m.pop("company")
        cid = company_id_map.get(company_name)
        if cid:
            m["company_id"] = cid
            CompetitiveMentionRepo.insert(m)
            mention_count += 1

    console.print(f"[green]Seeded {company_count} companies, {signal_count} signals, {mention_count} competitive mentions[/green]")


@db_app.command()
def stats():
    """Show database statistics."""
    try:
        data = {
            "Companies": CompanyRepo.count(),
            "AI Signals": SignalRepo.count(),
            "Competitive Mentions": CompetitiveMentionRepo.count(),
            "Database Path": str(get_db_path()),
        }
        stats_panel(data)
    except Exception:
        console.print("[red]Database not initialized. Run: emea-intel db init[/red]")


@db_app.command()
def reset():
    """Drop and recreate the database."""
    path = get_db_path()
    if path.exists():
        confirm = typer.confirm(f"Delete {path} and recreate?")
        if not confirm:
            raise typer.Abort()
        path.unlink()
    init_db()
    console.print("[green]Database reset complete.[/green]")
