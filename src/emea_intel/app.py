"""Main Typer application with command groups."""

import typer

from emea_intel.cli.db_admin import db_app
from emea_intel.cli.search import search_app
from emea_intel.cli.collect import collect_app
from emea_intel.cli.analyze import analyze_app
from emea_intel.cli.export import export_app

app = typer.Typer(
    name="emea-intel",
    help="EMEA Industries Market Intelligence Tool - Track enterprise AI adoption across EMEA markets",
    no_args_is_help=True,
)

app.add_typer(db_app, name="db", help="Database management")
app.add_typer(search_app, name="search", help="Search companies and signals")
app.add_typer(collect_app, name="collect", help="Collect data from external sources")
app.add_typer(analyze_app, name="analyze", help="Analyze signals and generate intelligence")
app.add_typer(export_app, name="export", help="Export data for CRM import")


@app.callback()
def main():
    """EMEA Industries Market Intelligence Tool.

    Track enterprise AI adoption signals, identify prospects,
    and generate account intelligence across EMEA markets.
    """
    pass


if __name__ == "__main__":
    app()
