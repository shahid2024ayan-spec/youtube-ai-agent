"""One central agent coordinating deterministic workflow modules."""
from pathlib import Path
from modules.memory import Memory
from modules.renderer import render_video
from modules.trends import collect_trends, choose_relevant_topic
from modules.writer import create_script
from modules.youtube import upload_video


class YouTubeAgent:
    def __init__(self, output_dir="output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.memory = Memory(self.output_dir / "agent_memory.sqlite3")

    def research(self):
        return collect_trends()

    def choose_topic(self):
        import os
        niche = os.getenv("CHANNEL_NICHE", "practical digital skills, graphic design and AI tools for beginners")
        return choose_relevant_topic(self.research(), niche, self.memory.recent_topics(20))

    def create_draft(self, topic, language="English"):
        import json
        draft = create_script(topic, language)
        folder = self.output_dir / draft["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        script_path = folder / "script.md"
        metadata_path = folder / "metadata.json"
        script_path.write_text(draft["markdown"], encoding="utf-8")
        metadata_path.write_text(json.dumps(draft["metadata"], indent=2, ensure_ascii=False), encoding="utf-8")
        self.memory.record(topic, str(folder))
        return {**draft, "folder": folder, "script_path": script_path, "metadata_path": metadata_path}

    def render(self, draft):
        return render_video(draft, Path(draft["folder"]))

    def publish(self, rendered, privacy="private", publish_at=None):
        return upload_video(Path(rendered["video_path"]), Path(rendered["thumbnail_path"]), Path(rendered["metadata_path"]), privacy, publish_at)
