# YouTube AI Agent

A free-first, single-agent YouTube content workflow designed to be developed and operated from Android (Termux/Pydroid where supported).

## Current status

This repository is the project foundation. The first milestone is a safe local prototype that can research public trend signals, prepare an original video brief and script, and render a draft video when the required local tools are installed.

**Not yet implemented:** authenticated YouTube uploads, automatic scheduling, performance-based optimization, and unattended background execution. These require explicit Google/YouTube OAuth setup and testing.

## Design principles

- One central agent; separate Python modules are ordinary functions, not separate agents.
- No paid APIs or subscriptions required by the core prototype.
- No API keys or OAuth secrets committed to Git.
- Generate drafts first; publishing remains disabled until OAuth is configured and the user enables it.
- Respect YouTube policies, copyright, and source licensing. Never download or reuse arbitrary copyrighted videos.
- Use trend signals as suggestions, not as guarantees of views or monetization.

## Quick start (Termux)

```bash
pkg update -y
pkg install -y python ffmpeg git
git clone https://github.com/shahid2024ayan-spec/youtube-ai-agent.git
cd youtube-ai-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py --help
```

Pydroid 3 may run parts of the project, but FFmpeg and some Python packages are more reliable in Termux.

## Project stages

1. **Foundation:** configuration, trend research, script drafting and local project state.
2. **Video production:** voice, captions, visuals and FFmpeg rendering.
3. **YouTube integration:** OAuth consent, private/unlisted test upload, then user-approved publishing.
4. **Analytics:** read channel/video metrics and improve future drafts.
5. **Automation:** scheduled runs with safe limits and failure notifications.

## Free-service limitations

Free access is not unlimited. Google API quotas, platform rate limits, device battery/background restrictions and free hosting quotas can limit automation. No service can guarantee monetization in 30 days.

## Safety

Never paste OAuth tokens, client secrets, passwords or API keys into chat or commit them to this repository. Use local environment variables or an ignored secrets file.
