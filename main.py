"""CLI for the single-agent YouTube workflow."""
from __future__ import annotations
import argparse
import json
from dotenv import load_dotenv
from agent import YouTubeAgent
from modules.youtube import connect_youtube
from modules.analytics import recent_analytics


def main() -> int:
    load_dotenv()
    p = argparse.ArgumentParser(description="Free-first YouTube video workflow")
    p.add_argument("--research", action="store_true")
    p.add_argument("--analytics", action="store_true", help="Read recent private channel analytics")
    p.add_argument("--connect-youtube", action="store_true", help="Authorize Google and verify the selected channel")
    p.add_argument("--topic")
    p.add_argument("--auto", action="store_true")
    p.add_argument("--render", action="store_true")
    p.add_argument("--publish", action="store_true")
    p.add_argument("--privacy", choices=("private", "unlisted", "public"), default="private")
    p.add_argument("--publish-at", help="Future timezone-aware ISO time, e.g. 2026-12-08T12:00:00Z")
    p.add_argument("--language", default="English")
    p.add_argument("--output", default="output")
    args = p.parse_args()
    if args.connect_youtube:
        print(json.dumps(connect_youtube(), indent=2, ensure_ascii=False))
        return 0
    if args.analytics:
        print(json.dumps(recent_analytics(), indent=2, ensure_ascii=False))
        return 0
    agent = YouTubeAgent(args.output)
    if args.research:
        print(json.dumps(agent.research(), indent=2, ensure_ascii=False))
        return 0
    if args.publish and not args.render:
        p.error("--publish requires --render")
    topic = args.topic
    if args.auto:
        topic = agent.choose_topic()
        print("Selected topic:", topic)
    if not topic:
        p.print_help()
        return 0
    draft = agent.create_draft(topic, args.language)
    print("Script:", draft["script_path"])
    if not args.render:
        print("Draft saved. Add --render to create MP4.")
        return 0
    rendered = agent.render(draft)
    print(json.dumps(rendered, indent=2))
    if args.publish:
        print(json.dumps(agent.publish(rendered, args.privacy, args.publish_at), indent=2))
    else:
        print("Not uploaded. Review video first; use --publish only when ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
