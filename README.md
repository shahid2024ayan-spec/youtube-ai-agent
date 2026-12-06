# YouTube AI Agent

Free-first, Android-friendly single-agent workflow: trend research, original script drafts, narrated slide videos, thumbnails, subtitles, optional YouTube uploads, and private channel analytics.

**Honest status:** local content production and official YouTube Data API upload code are implemented. Direct upload and private analytics require your own Google Cloud OAuth client and one-time Google authorization. Nothing uploads unless you explicitly use `--publish`. This project does not guarantee views, subscribers, or monetization.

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

## Connect YouTube

Follow [docs/YOUTUBE_OAUTH.md](docs/YOUTUBE_OAUTH.md). Once `client_secret.json` is in the project folder, run `python main.py --connect-youtube`. The Google authorization flow verifies the channel linked to the Google account you approve. This is separate from vidIQ. Do not share OAuth files or tokens in chat.

## Commands

- `python main.py --research` — public trend signals.
- `python main.py --auto --render` — select topic and make draft video.
- `python main.py --topic "..." --render` — make a selected topic video.
- `python main.py --connect-youtube` — authorize and verify your channel.
- `python main.py --analytics` — recent channel analytics.
- `python main.py --topic "..." --render --publish --privacy private` — upload privately.
- Add `--privacy public` only when you explicitly intend immediate public publishing.
- Use `--language "Roman Urdu"` for Roman Urdu script. Set `TTS_VOICE=ur-PK-AsadNeural` in `.env` to try a native Urdu voice.

## Free-service and quality limits

Google Trends RSS and Edge TTS are online third-party services; availability and terms can change. Edge TTS is not an unlimited guaranteed service. Google API quota and OAuth policies apply. The starter writer is template-based, not a hidden paid LLM; review and improve each script, add real demonstrations, and verify factual claims. Do not mass-produce repetitive low-value content or reuse copyrighted media without rights. The renderer makes slide-based videos, not studio footage.

GitHub Actions can make two daily drafts; it is manual/approval-gated for uploads by default. Keep publishing private until reviewed.
