"""Narrated slide video rendering using Pillow, Edge TTS and FFmpeg."""
import asyncio
import os
import shutil
import subprocess
from pathlib import Path
from textwrap import wrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", "/system/fonts/Roboto-Bold.ttf" if bold else "/system/fonts/Roboto-Regular.ttf"]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw_card(path, heading, body, index, total):
    im = Image.new("RGB", (W, H), (12, 20, 42))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=(int(12+15*t), int(20+25*t), int(42+45*t)))
    d.rounded_rectangle((64, 90, W-64, H-90), radius=42, outline=(70, 160, 220), width=5)
    d.text((100, 145), "EARN WITH SKILLS", font=font(34, True), fill=(95, 210, 255))
    d.text((100, 250), f"{index:02d} / {total:02d}", font=font(28), fill=(190, 205, 225))
    y = 430
    for line in wrap(heading, 22):
        d.text((100, y), line, font=font(64, True), fill="white")
        y += 86
    y += 60
    for line in wrap(body, 29):
        d.text((100, y), line, font=font(42), fill=(220, 232, 245))
        y += 65
    d.text((100, H-190), "Follow for practical beginner tutorials", font=font(28), fill=(95, 210, 255))
    im.save(path)


async def make_voice(text, path):
    import edge_tts
    await edge_tts.Communicate(text, os.getenv("TTS_VOICE", "en-US-GuyNeural")).save(str(path))


def render_video(draft, output_dir):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg missing. In Termux run: pkg install ffmpeg")
    output_dir = Path(output_dir)
    scenes = output_dir / "scenes"
    scenes.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, (heading, body) in enumerate(draft["sections"], 1):
        p = scenes / f"scene_{i:02d}.png"
        draw_card(p, heading, body, i, len(draft["sections"]))
        paths.append(p)

    thumb = Image.new("RGB", (1280, 720), (12, 20, 42))
    td = ImageDraw.Draw(thumb)
    td.rounded_rectangle((35, 35, 1245, 685), radius=32, outline=(70, 160, 220), width=8)
    y = 180
    for line in wrap(draft["metadata"]["title"], 26):
        td.text((90, y), line, font=font(72, True), fill="white")
        y += 95
    td.text((95, 590), "EARN WITH SKILLS", font=font(34, True), fill=(95, 210, 255))
    thumbnail = output_dir / "thumbnail.png"
    thumb.save(thumbnail)

    voice = output_dir / "voiceover.mp3"
    asyncio.run(make_voice(draft["narration"], voice))
    seconds = max(20, len(draft["narration"].split()) / 2.25 + 5)
    each = seconds / len(paths)
    concat = output_dir / "slides.txt"
    with concat.open("w", encoding="utf-8") as f:
        for p in paths:
            f.write(f"file '{p.as_posix()}'\nduration {each:.3f}\n")
        f.write(f"file '{paths[-1].as_posix()}'\n")
    video = output_dir / "video.mp4"
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-i", str(voice),
           "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(video)]
    subprocess.run(cmd, check=True, capture_output=True, text=True)

    srt = output_dir / "captions.srt"
    def stamp(sec):
        whole = int(sec)
        ms = int((sec - whole) * 1000)
        return f"{whole//3600:02}:{(whole%3600)//60:02}:{whole%60:02},{ms:03}"
    with srt.open("w", encoding="utf-8") as f:
        for i, (h, b) in enumerate(draft["sections"]):
            f.write(f"{i+1}\n{stamp(i*each)} --> {stamp((i+1)*each)}\n{h}: {b}\n\n")
    return {"video_path": str(video), "thumbnail_path": str(thumbnail), "captions_path": str(srt), "metadata_path": str(output_dir / "metadata.json"), "duration_estimate_seconds": round(seconds, 1)}
