"""Rich table formatters for CLI output."""

from rich.table import Table
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from emea_intel.constants import EMEA_COUNTRIES, INDUSTRY_VERTICALS

console = Console()


def _score_color(score: float) -> str:
    if score >= 70:
        return "green"
    elif score >= 40:
        return "yellow"
    return "red"


def _country_name(code: str) -> str:
    return EMEA_COUNTRIES.get(code, code)


def _industry_name(key: str) -> str:
    return INDUSTRY_VERTICALS.get(key, key.title())


def company_table(companies: list[dict], title: str = "Companies") -> None:
    table = Table(title=title, show_lines=False, padding=(0, 1))
    table.add_column("#", style="dim", width=4)
    table.add_column("Company", style="bold white", min_width=20)
    table.add_column("Country", min_width=8)
    table.add_column("Industry", min_width=12)
    table.add_column("Size", width=10)
    table.add_column("Score", justify="right", width=6)
    table.add_column("Signals", justify="right", width=8)
    table.add_column("Latest Signal", width=12)

    for i, c in enumerate(companies, 1):
        score = c.get("ai_score", 0) or 0
        score_text = Text(f"{score:.0f}", style=_score_color(score)) if score > 0 else Text("-", style="dim")
        sig_count = c.get("signal_count", 0) or 0
        latest = c.get("latest_signal") or "-"

        table.add_row(
            str(i),
            c["name"],
            _country_name(c["country"]),
            _industry_name(c["industry"]),
            c.get("size_category", "-"),
            score_text,
            str(sig_count) if sig_count else "-",
            str(latest),
        )

    console.print(table)
    console.print(f"  [dim]{len(companies)} companies found[/dim]\n")


def signal_table(signals: list[dict], title: str = "AI Signals") -> None:
    table = Table(title=title, show_lines=False, padding=(0, 1))
    table.add_column("Date", width=12)
    table.add_column("Company", style="bold", min_width=16)
    table.add_column("Type", width=14)
    table.add_column("Title", min_width=30)
    table.add_column("Conf.", justify="right", width=5)
    table.add_column("Source", width=8)

    for s in signals:
        conf = s.get("confidence", 0)
        conf_text = Text(f"{conf:.0%}", style=_score_color(conf * 100))

        table.add_row(
            str(s.get("published_date", "-")),
            s.get("company_name", "-"),
            s.get("signal_type", "-").replace("_", " ").title(),
            s.get("title", "-")[:60],
            conf_text,
            s.get("source_type", "-"),
        )

    console.print(table)
    console.print(f"  [dim]{len(signals)} signals found[/dim]\n")


def prospect_table(prospects: list[dict], title: str = "Ranked Prospects") -> None:
    table = Table(title=title, show_lines=False, padding=(0, 1))
    table.add_column("Rank", style="bold", width=5)
    table.add_column("Company", style="bold white", min_width=20)
    table.add_column("Country", width=10)
    table.add_column("Industry", width=15)
    table.add_column("Score", justify="right", width=8)
    table.add_column("Signals", justify="right", width=8)
    table.add_column("Recency", justify="right", width=8)
    table.add_column("Intensity", justify="right", width=9)

    for i, p in enumerate(prospects, 1):
        score = p.get("overall_score", 0)
        table.add_row(
            str(i),
            p["name"],
            _country_name(p["country"]),
            _industry_name(p["industry"]),
            Text(f"{score:.0f}/100", style=_score_color(score)),
            str(p.get("signal_count", 0)),
            f"{p.get('recency_score', 0):.0f}",
            f"{p.get('intensity_score', 0):.0f}",
        )

    console.print(table)
    console.print(f"  [dim]Showing top {len(prospects)} prospects[/dim]\n")


def stats_panel(stats: dict) -> None:
    text = "\n".join(f"  {k}: [bold]{v}[/bold]" for k, v in stats.items())
    console.print(Panel(text, title="Database Statistics", border_style="blue"))


def comparison_table(data: dict, title: str = "Market Comparison") -> None:
    """Side-by-side comparison of segments."""
    segments = list(data.keys())
    table = Table(title=title, show_lines=True, padding=(0, 1))
    table.add_column("Metric", style="bold", min_width=20)
    for seg in segments:
        table.add_column(seg, min_width=15, justify="center")

    metrics = ["total_companies", "total_signals", "avg_score", "top_company"]
    labels = ["Companies", "AI Signals", "Avg. Score", "Top Company"]

    for label, metric in zip(labels, metrics):
        row = [label]
        for seg in segments:
            val = data[seg].get(metric, "-")
            if metric == "avg_score" and isinstance(val, (int, float)):
                row.append(Text(f"{val:.0f}", style=_score_color(val)))
            else:
                row.append(str(val))
        table.add_row(*row)

    console.print(table)
