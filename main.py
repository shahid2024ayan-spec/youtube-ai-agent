"""Entry point for the single-agent YouTube workflow."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from agent import YouTubeAgent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Free-first YouTube content assistant")
    parser.add_argument("--research", action="store_true", help="Collect public trend signals")
    parser.add_argument("--topic", help="Topic to draft a video about")
    parser.add_argument("--language", default="English", help="Script language (default: English)")
    parser.add_argument("--output", default="output", help="Output directory")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    agent = YouTubeAgent(output_dir=Path(args.output))
    if args.research:
        results = agent.research()
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0
    if args.topic:
        brief = agent.create_draft(args.topic, language=args.language)
        print(f"Draft saved: {brief['file']}")
        return 0
    print("Choose --research or --topic 'your topic'.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
