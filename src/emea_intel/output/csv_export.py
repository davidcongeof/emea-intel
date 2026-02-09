"""CSV export with CRM-compatible field mapping."""

import csv
from pathlib import Path

from rich.console import Console

from emea_intel.constants import EMEA_COUNTRIES, INDUSTRY_VERTICALS

console = Console()

# CRM field mappings
FIELD_MAPS = {
    "generic": {
        "Company Name": "name",
        "Website": "domain",
        "Country": "country",
        "Industry": "industry",
        "AI Adoption Score": "overall_score",
        "Signal Count": "signal_count",
        "Recency Score": "recency_score",
        "Intensity Score": "intensity_score",
        "Competitive Score": "competitive_score",
    },
    "salesforce": {
        "Account Name": "name",
        "Website": "domain",
        "Billing Country": "country",
        "Industry": "industry",
        "AI_Adoption_Score__c": "overall_score",
        "Signal_Count__c": "signal_count",
        "Recency_Score__c": "recency_score",
        "Rating": "rating",
    },
    "hubspot": {
        "Company name": "name",
        "Company domain name": "domain",
        "Country/Region": "country",
        "Industry": "industry",
        "AI Adoption Score": "overall_score",
        "Number of Signals": "signal_count",
        "Lead Status": "lead_status",
    },
}


def _get_rating(score: float) -> str:
    if score >= 70:
        return "Hot"
    elif score >= 40:
        return "Warm"
    return "Cold"


def export_prospects_csv(
    prospects: list[dict],
    output_path: str = "emea_prospects.csv",
    format: str = "generic",
) -> Path:
    """Export prospect list to CSV.

    Args:
        prospects: List of prospect dicts from scorer
        output_path: Output file path
        format: CRM format ('generic', 'salesforce', 'hubspot')

    Returns:
        Path to created file
    """
    field_map = FIELD_MAPS.get(format, FIELD_MAPS["generic"])
    path = Path(output_path)

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(field_map.keys()))
        writer.writeheader()

        for p in prospects:
            row = {}
            for csv_field, data_field in field_map.items():
                if data_field == "country":
                    row[csv_field] = EMEA_COUNTRIES.get(p.get("country", ""), p.get("country", ""))
                elif data_field == "industry":
                    row[csv_field] = INDUSTRY_VERTICALS.get(p.get("industry", ""), p.get("industry", ""))
                elif data_field == "domain":
                    row[csv_field] = p.get("domain", "")
                elif data_field == "rating":
                    row[csv_field] = _get_rating(p.get("overall_score", 0))
                elif data_field == "lead_status":
                    score = p.get("overall_score", 0)
                    row[csv_field] = "Open" if score >= 40 else "New"
                else:
                    row[csv_field] = p.get(data_field, "")
            writer.writerow(row)

    console.print(f"[green]Exported {len(prospects)} prospects to {path}[/green]")
    return path
