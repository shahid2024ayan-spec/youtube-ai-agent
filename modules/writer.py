"""Deterministic starter script generator; no external AI key required."""
from __future__ import annotations

from datetime import datetime, timezone


def create_script(topic: str, language: str = "English") -> dict:
    topic = topic.strip()
    if not topic:
        raise ValueError("Topic cannot be empty.")

    # This is a transparent starter template, not an LLM or factual research engine.
    if language.lower() in {"roman urdu", "urdu roman"}:
        sections = [
            ("Hook", f"Kya aap jantay hain ke {topic} aap ke liye kyun important ho sakta hai?"),
            ("Intro", f"Aaj hum {topic} ko simple aur practical andaaz mein samjhenge."),
            ("Main points", f"Point 1: {topic} ki basic samajh hasil karein.\nPoint 2: Is ke faide aur limitations verify karein.\nPoint 3: Chhoti practical example ke zariye apply karein."),
            ("Takeaway", f"{topic} ke bare mein koi bhi claim publish karne se pehle reliable sources se verify karein."),
            ("Call to action", "Agar video useful lagi ho to subscribe karein aur apna sawal comments mein likhein."),
        ]
    else:
        sections = [
            ("Hook", f"What if you could understand {topic} in just a few minutes?"),
            ("Intro", f"In this video, we break {topic} into clear, practical ideas."),
            ("Main points", f"1. Start with the core idea of {topic}.\n2. Check its benefits and limitations.\n3. Apply it through a simple, real-world example."),
            ("Takeaway", f"Verify specific claims about {topic} with reliable sources before publishing."),
            ("Call to action", "If this was useful, subscribe and leave your question in the comments."),
        ]

    markdown = f"# {topic}\n\n"
    markdown += f"> Draft generated at {datetime.now(timezone.utc).isoformat()}\n\n"
    markdown += "\n\n".join(f"## {heading}\n\n{body}" for heading, body in sections)
    markdown += "\n"
    return {"topic": topic, "language": language, "markdown": markdown}
