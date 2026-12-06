# Android / Termux setup

Termux is recommended. Pydroid 3 can run some Python-only parts, but FFmpeg and long background tasks are more reliable in Termux.

```bash
pkg update -y
pkg install -y python ffmpeg git
git clone https://github.com/shahid2024ayan-spec/youtube-ai-agent.git
cd youtube-ai-agent
bash scripts/install_termux.sh
python main.py --research
python main.py --topic "3 free graphic design skills beginners can practice" --render
```

Open `output/<topic>/video.mp4` and review it. Keep Termux open during rendering and disable battery optimization for Termux if Android interrupts it. Android may stop background tasks when the phone sleeps or powers off; this is not a guaranteed always-on scheduler.
