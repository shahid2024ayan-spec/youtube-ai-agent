# YouTube AI Agent

Free-first, Android-friendly single-agent workflow: trend research, original script drafts, narrated slide videos, thumbnails, subtitles, and optional YouTube uploads.

**Honest status:** local content production and official YouTube Data API upload code are implemented. Direct upload still requires your own Google Cloud OAuth client and one-time Google authorization. Nothing uploads unless you explicitly use `--publish`. This project does not guarantee views, subscribers, or monetization.

## Android / Termux

```bash
pkg update -y
pkg install -y python ffmpeg git
git clone https://github.com/shahid2024ayan-spec/youtube-ai-agent.git
cd youtube-ai-agent
bash scripts/install_termux.sh
python main.py --research
python main.py --auto --render
```

Output is saved in `output/<topic>/`: script, MP4, thumbnail, subtitles and metadata.

## YouTube connection

Follow [docs/YOUTUBE_OAUTH.md](docs/YOUTUBE_OAUTH.md). Create a Google Cloud project, enable YouTube Data API v3, download an OAuth Desktop client JSON as `client_secret.json`, then authorize with a private test upload:

```bash
python main.py --topic "test upload" --render --publish --privacy private
```

vidIQ channel connection is separate and does not grant this program upload access. Do not share OAuth files or tokens in chat.

## Commands

- `python main.py --research` — public trend signals.
- `python main.py --auto --render` — select topic and make draft video.
- `python main.py --topic "..." --render` — make a selected topic video.
- `python main.py --topic "..." --render --publish --privacy private` — upload privately.
- Add `--privacy public` only when you explicitly intend immediate public publishing.
- Use `--language "Roman Urdu"` for Roman Urdu script. Change `TTS_VOICE` in `.env` for narration voice.

## Free-service and quality limits

Google Trends RSS and Edge TTS are online third-party services; availability and terms can change. Edge TTS is not an unlimited guaranteed service. Google API quota and OAuth policies apply. The starter writer is template-based, not a hidden paid LLM; review and improve each script, add real demonstrations, and verify factual claims. Do not mass-produce repetitive low-value content or reuse copyrighted media without rights. The renderer makes slide-based videos, not studio footage.

GitHub Actions is manual by default. See [docs/YOUTUBE_OAUTH.md](docs/YOUTUBE_OAUTH.md) before adding OAuth secrets or enabling automated publishing. Keep publishing private until reviewed.
