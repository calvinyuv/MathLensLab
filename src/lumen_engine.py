"""Minimal engine for curating research log entries."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from random import choice, randint
import json


@dataclass
class Theme:
    id: str
    title: str
    description: str
    difficulty: str
    notes: list[str]


def load_themes(source: Path) -> list[Theme]:
    """Load mock theme definitions for quick experiments."""
    raw = json.loads(source.read_text())
    themes: list[Theme] = []
    for record in raw:
        record_notes = record.get("notes", [])
        themes.append(
            Theme(
                id=record["id"],
                title=record["title"],
                description=record["description"],
                difficulty=record.get("difficulty", "unknown"),
                notes=record_notes,
            )
        )
    return themes


def pick_theme(themes: list[Theme]) -> Theme:
    """Choose a theme for the next entry."""
    return choice(themes)


def render_entry(theme: Theme) -> str:
    """Draft a log entry describing the chosen theme."""
    timestamp = datetime.utcnow().isoformat()
    note = choice(theme.notes) if theme.notes else "Set a new note."
    chance = randint(1, 5)
    reflection = "" if chance <= 2 else "Made a quick experiment and observed something odd."
    return (
        f"# {theme.title}\n"
        f"Captured {theme.description} (difficulty: {theme.difficulty}) on {timestamp} UTC.\n"
        f"Random note: {note}\n"
        f"Reflection: {reflection}\n"
    )


def save_entry(entry: str, destination: Path) -> None:
    """Persist the drafted entry so the CLI can open it later."""
    destination.write_text(entry, encoding="utf-8")
