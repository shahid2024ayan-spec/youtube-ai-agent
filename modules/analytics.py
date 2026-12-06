"""Read channel-level YouTube Analytics reports."""
from datetime import date, timedelta
from googleapiclient.discovery import build
from modules.youtube import youtube_credentials


def recent_analytics(days=7):
    if days < 1 or days > 90:
        raise ValueError("days must be between 1 and 90")
    end = date.today() - timedelta(days=2)  # YouTube Analytics data is not always same-day complete.
    start = end - timedelta(days=days - 1)
    api = build("youtubeAnalytics", "v2", credentials=youtube_credentials())
    result = api.reports().query(
        ids="channel==MINE",
        startDate=start.isoformat(),
        endDate=end.isoformat(),
        metrics="views,estimatedMinutesWatched,subscribersGained,likes,comments",
        dimensions="day",
        sort="day",
    ).execute()
    return {
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "headers": [h.get("name") for h in result.get("columnHeaders", [])],
        "rows": result.get("rows", []),
        "note": "Recent analytics may be delayed. Use these numbers as directional feedback, not a guarantee of future performance.",
    }
