"""Simple CLI wrapper for drafting entries."""

from argparse import ArgumentParser
from pathlib import Path

from src.lumen_engine import load_themes, pick_theme, render_entry, save_entry


DEFAULT_SOURCE = Path("data/mock_themes.json")
DEFAULT_OUTPUT = Path("logs/latest-entry.md")


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Draft a quick LumenAtlas log entry.")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE, help="Path to theme JSON.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Destination for the drafted entry.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    themes = load_themes(args.source)
    selection = pick_theme(themes)
    entry = render_entry(selection)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    save_entry(entry, args.output)
    print(f"Wrote entry for {selection.title} to {args.output}")


if __name__ == "__main__":
    main()
