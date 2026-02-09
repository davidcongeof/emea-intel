"""GDELT DOC 2.0 API collector for global news articles."""

import time
from typing import Generator

from rich.console import Console

from emea_intel.collectors.base import BaseCollector
from emea_intel.constants import EMEA_COUNTRIES

console = Console()

# GDELT uses FIPS country codes, not ISO
ISO_TO_FIPS = {
    "GB": "UK", "DE": "GM", "FR": "FR", "NL": "NL", "NO": "NO",
    "SE": "SW", "DK": "DA", "FI": "FI", "IT": "IT", "ES": "SP",
    "CH": "SZ", "AT": "AU", "BE": "BE", "IE": "EI", "PL": "PL",
    "AE": "AE", "SA": "SA", "ZA": "SF", "NG": "NI", "KE": "KE",
}


class GDELTCollector(BaseCollector):
    @property
    def name(self) -> str:
        return "gdelt"

    def health_check(self) -> bool:
        try:
            from gdeltdoc import GdeltDoc
            gd = GdeltDoc()
            return True
        except Exception:
            return False

    def collect(
        self,
        query: str,
        country: str | None = None,
        max_records: int = 50,
        days_back: int = 90,
    ) -> Generator[dict, None, None]:
        """Query GDELT DOC API for articles matching query terms.

        Args:
            query: Search keywords (e.g. "artificial intelligence")
            country: ISO country code to filter by
            max_records: Maximum articles to return
            days_back: How far back to search (max ~90 days for GDELT)
        """
        try:
            from gdeltdoc import GdeltDoc, Filters
        except ImportError:
            console.print("[red]gdeltdoc not installed. Run: pip install gdeltdoc[/red]")
            return

        from datetime import datetime, timedelta

        start_date = (datetime.now() - timedelta(days=min(days_back, 90))).strftime("%Y-%m-%d")
        end_date = datetime.now().strftime("%Y-%m-%d")

        fips_country = None
        if country:
            fips_country = ISO_TO_FIPS.get(country.upper())

        try:
            f = Filters(
                keyword=query,
                start_date=start_date,
                end_date=end_date,
                country=fips_country,
                num_records=max_records,
            )

            gd = GdeltDoc()
            df = gd.article_search(f)

            if df is None or df.empty:
                return

            for _, row in df.iterrows():
                yield {
                    "title": row.get("title", ""),
                    "url": row.get("url", ""),
                    "source_url": row.get("url", ""),
                    "domain": row.get("domain", ""),
                    "source_country": row.get("sourcecountry", ""),
                    "language": row.get("language", ""),
                    "published_date": str(row.get("seendate", ""))[:10],
                    "source_type": "gdelt",
                }
                time.sleep(0.1)  # Be respectful

        except Exception as e:
            console.print(f"[red]GDELT error: {e}[/red]")
