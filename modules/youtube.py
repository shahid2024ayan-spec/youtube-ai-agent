"""Official YouTube Data API OAuth, channel verification, uploads and analytics credentials."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]


def youtube_credentials():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    token = Path(os.getenv("YOUTUBE_TOKEN_FILE", "token.json"))
    client = Path(os.getenv("YOUTUBE_CLIENT_SECRETS_FILE", "client_secret.json"))
    creds = Credentials.from_authorized_user_file(str(token), SCOPES) if token.exists() else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not client.exists():
                raise FileNotFoundError(f"Missing {client}; follow docs/YOUTUBE_OAUTH.md")
            flow = InstalledAppFlow.from_client_secrets_file(str(client), SCOPES)
            creds = flow.run_local_server(host="127.0.0.1", port=0, open_browser=False,
                authorization_prompt_message="Open this URL in your phone browser: {url}",
                success_message="YouTube authorization complete. You may close this tab.")
        token.write_text(creds.to_json(), encoding="utf-8")
    return creds


def youtube_service():
    from googleapiclient.discovery import build
    return build("youtube", "v3", credentials=youtube_credentials())


def connect_youtube():
    yt = youtube_service()
    data = yt.channels().list(part="snippet,statistics", mine=True).execute()
    items = data.get("items", [])
    if not items:
        raise RuntimeError("Google authorization succeeded, but no YouTube channel was found for this account.")
    channel = items[0]
    return {
        "channel_id": channel["id"],
        "title": channel["snippet"]["title"],
        "custom_url": channel["snippet"].get("customUrl"),
        "subscriber_count": channel.get("statistics", {}).get("subscriberCount"),
        "video_count": channel.get("statistics", {}).get("videoCount"),
        "status": "connected",
    }


def upload_video(video_path, thumbnail_path, metadata_path, privacy="private", publish_at=None):
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    video_path, thumbnail_path, metadata_path = Path(video_path), Path(thumbnail_path), Path(metadata_path)
    if not video_path.exists():
        raise FileNotFoundError(video_path)
    meta = json.loads(metadata_path.read_text(encoding="utf-8"))
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}
    if publish_at:
        if privacy != "private":
            raise ValueError("Scheduled uploads must use private privacy status.")
        when = datetime.fromisoformat(publish_at.replace("Z", "+00:00"))
        if when.tzinfo is None or when <= datetime.now(timezone.utc):
            raise ValueError("publish_at must be a future timezone-aware ISO timestamp.")
        status["publishAt"] = when.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    body = {"snippet": {"title": meta["title"][:100], "description": meta["description"][:5000],
                        "tags": meta.get("tags", [])[:500], "categoryId": meta.get("categoryId", "27")}, "status": status}
    yt = build("youtube", "v3", credentials=youtube_credentials())
    media = MediaFileUpload(str(video_path), mimetype="video/mp4", chunksize=-1, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media, notifySubscribers=False)
    response = None
    while response is None:
        _, response = req.next_chunk()
    video_id = response["id"]
    thumb_uploaded = False
    if thumbnail_path.exists():
        yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumbnail_path), mimetype="image/png")).execute()
        thumb_uploaded = True
    return {"video_id": video_id, "url": f"https://www.youtube.com/watch?v={video_id}", "privacy": privacy, "thumbnail_uploaded": thumb_uploaded, "publish_at": status.get("publishAt")}
