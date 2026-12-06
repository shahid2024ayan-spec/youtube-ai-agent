"""Free public trend signals from Google Trends RSS."""
import os
import xml.etree.ElementTree as ET
import requests

URL = "https://trends.google.com/trending/rss?geo={geo}"
HEADERS = {"User-Agent": "Mozilla/5.0 YouTubeAIAgent/1.0"}


def collect_trends(limit=30):
    geo = os.getenv("TREND_GEO", "PK").upper()
    try:
        response = requests.get(URL.format(geo=geo), headers=HEADERS, timeout=20)
        response.raise_for_status()
        root = ET.fromstring(response.content)
        result = []
        for item in root.findall(".//item")[:limit]:
            title = (item.findtext("title") or "").strip()
            if title:
                result.append({"title": title, "url": (item.findtext("link") or "").strip(), "source": "Google Trends RSS", "geo": geo})
        return result
    except (requests.RequestException, ET.ParseError) as exc:
        return [{"error": str(exc), "source": "Google Trends RSS", "geo": geo}]


def choose_relevant_topic(signals, niche, recent=None):
    seen = {x.casefold().strip() for x in (recent or [])}
    terms = ("skill", "design", "ai", "freelanc", "earning", "online", "creator", "tool", "business", "job", "work", "app")
    for item in signals:
        title = (item.get("title") or "").strip()
        if title and title.casefold() not in seen and any(t in title.casefold() for t in terms):
            return f"What beginners can learn from {title}"
    evergreen = [
        "3 free graphic design skills beginners can practice on a phone",
        "How to build a simple portfolio with no investment",
        "5 beginner mistakes when learning AI tools",
        "How to make a clean social media post design",
        "A practical first step to earning with a digital skill",
    ]
    for topic in evergreen:
        if topic.casefold() not in seen:
            return topic
    return f"A beginner guide to {niche}"
