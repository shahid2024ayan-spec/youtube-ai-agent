"""Collect lightweight public trend signals without paid APIs."""
from __future__ import annotations

import feedparser
import requests

GOOGLE_TRENDS_RSS = "https://trends.google.com/trending/rss?geo=US"
HEADERS = {"User-Agent": "YouTubeAIAgent/0.1 (trend research)"}


def collect_trends(limit: int = 20) -> list[dict]:
    """Return Google Trends RSS entries; gracefully report source failures."""
    try:
        response = requests.get(GOOGLE_TRENDS_RSS, headers=HEADERS, timeout=15)
        response.raise_for_status()
        feed = feedparser.parse(response.content)
        items = []
        for entry in feed.entries[:limit]:
            items.append({
                "title": entry.get("title", "").strip(),
                "url": entry.get("link", ""),
                "published": entry.get("published", ""),
                "source": "Google Trends RSS",
            })
        return items
    except Exception as exc:
        return [{
            "error": f"Trend source unavailable: {type(exc).__name__}: {exc}",
            "source": "Google Trends RSS",
        }]
