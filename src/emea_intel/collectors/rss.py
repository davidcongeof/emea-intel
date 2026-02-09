"""RSS feed collector for energy and tech industry news."""

from typing import Generator
from datetime import datetime

import feedparser
from rich.console import Console

from emea_intel.collectors.base import BaseCollector

console = Console()

# Curated RSS feeds relevant to EMEA enterprise AI adoption
RSS_FEEDS = {
    "energy": [
        "https://www.energyvoice.com/feed/",
        "https://www.offshore-technology.com/feed/",
        "https://renewablesnow.com/news/feed/",
    ],
    "tech": [
        "https://techcrunch.com/tag/artificial-intelligence/feed/",
        "https://www.theregister.com/software/ai_ml/headlines.atom",
    ],
    "general": [
        "https://feeds.bbci.co.uk/news/technology/rss.xml",
    ],
}


class RSSCollector(BaseCollector):
    @property
    def name(self) -> str:
        return "rss"

    def health_check(self) -> bool:
        try:
            feed = feedparser.parse("https://feeds.bbci.co.uk/news/technology/rss.xml")
            return len(feed.entries) > 0
        except Exception:
            return False

    def collect(
        self,
        query: str = "",
        category: str | None = None,
        max_per_feed: int = 20,
        **kwargs,
    ) -> Generator[dict, None, None]:
        """Poll RSS feeds and yield articles matching query keywords.

        Args:
            query: Keywords to filter articles (space-separated, any match)
            category: Feed category ('energy', 'tech', 'general', or None for all)
            max_per_feed: Max articles per feed
        """
        keywords = [k.lower() for k in query.split()] if query else []
        feeds = {}
        if category and category in RSS_FEEDS:
            feeds[category] = RSS_FEEDS[category]
        else:
            feeds = RSS_FEEDS

        for cat, urls in feeds.items():
            for url in urls:
                try:
                    feed = feedparser.parse(url)
                    count = 0
                    for entry in feed.entries:
                        if count >= max_per_feed:
                            break

                        title = entry.get("title", "")
                        summary = entry.get("summary", "")
                        text = f"{title} {summary}".lower()

                        if keywords and not any(k in text for k in keywords):
                            continue

                        pub_date = ""
                        if hasattr(entry, "published_parsed") and entry.published_parsed:
                            try:
                                pub_date = datetime(*entry.published_parsed[:6]).strftime("%Y-%m-%d")
                            except Exception:
                                pass

                        yield {
                            "title": title,
                            "description": summary[:500],
                            "url": entry.get("link", ""),
                            "source_url": entry.get("link", ""),
                            "published_date": pub_date,
                            "source_type": "rss",
                            "feed_category": cat,
                            "feed_url": url,
                        }
                        count += 1

                except Exception as e:
                    console.print(f"[yellow]RSS feed error ({url}): {e}[/yellow]")
