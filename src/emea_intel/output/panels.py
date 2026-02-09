"""Rich panel output for account briefs."""

from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from rich.markdown import Markdown
from rich.table import Table
from rich.text import Text

console = Console()


def account_brief_panel(brief: dict) -> None:
    """Render a full account brief as Rich panels."""
    name = brief.get("company_name", "Unknown")

    # Header
    console.print()
    console.print(Panel(
        f"[bold white]{name}[/bold white]\n"
        f"[dim]{brief.get('industry_context', '')}[/dim]",
        title="Account Intelligence Brief",
        border_style="cyan",
        padding=(1, 2),
    ))

    # AI Adoption Summary
    console.print(Panel(
        brief.get("ai_adoption_summary", "No data available."),
        title="AI Adoption Assessment",
        border_style="green",
        padding=(1, 2),
    ))

    # Key Signals
    signals = brief.get("key_signals", [])
    if signals:
        signals_md = "\n".join(f"- {s}" for s in signals)
        console.print(Panel(
            Markdown(signals_md),
            title="Key Signals",
            border_style="yellow",
            padding=(1, 2),
        ))

    # Potential Use Cases for Anthropic
    use_cases = brief.get("potential_use_cases", [])
    if use_cases:
        uc_md = "\n".join(f"- {uc}" for uc in use_cases)
        console.print(Panel(
            Markdown(uc_md),
            title="Potential Anthropic Use Cases",
            border_style="magenta",
            padding=(1, 2),
        ))

    # Talking Points
    points = brief.get("talking_points", [])
    if points:
        tp_md = "\n".join(f"- {tp}" for tp in points)
        console.print(Panel(
            Markdown(tp_md),
            title="Talking Points for First Meeting",
            border_style="blue",
            padding=(1, 2),
        ))

    # Competitive Landscape
    comp = brief.get("competitive_landscape", "")
    if comp:
        console.print(Panel(
            comp,
            title="Competitive Landscape",
            border_style="red",
            padding=(1, 2),
        ))

    # Recommended Approach
    approach = brief.get("recommended_approach", "")
    if approach:
        console.print(Panel(
            f"[bold]{approach}[/bold]",
            title="Recommended Approach",
            border_style="green",
            padding=(1, 2),
        ))

    # Risk Factors
    risks = brief.get("risk_factors", [])
    if risks:
        risks_md = "\n".join(f"- {r}" for r in risks)
        console.print(Panel(
            Markdown(risks_md),
            title="Risk Factors & Objections",
            border_style="red dim",
            padding=(1, 2),
        ))

    console.print()
