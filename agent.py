"""Central orchestrator. Modules are functions, not separate agents."""
from __future__ import annotations

from pathlib import Path

from modules.trends import collect_trends
from modules.writer import create_script


class YouTubeAgent:
    def __init__(self, output_dir: Path = Path("output")) -> None:
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def research(self) -> list[dict]:
        return collect_trends()

    def create_draft(self, topic: str, language: str = "English") -> dict:
        draft = create_script(topic=topic, language=language)
        path = self.output_dir / "latest_draft.md"
        path.write_text(draft["markdown"], encoding="utf-8")
        draft["file"] = str(path)
        return draft
