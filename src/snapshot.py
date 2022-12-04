"""Helpers for reviewing past drafts."""

from pathlib import Path
from typing import List


def list_entries(log_dir: Path) -> List[Path]:
    """Return log files under the given directory."""
    if not log_dir.exists():
        return []
    return sorted(p for p in log_dir.iterdir() if p.is_file())


def summarize_entry(entry_path: Path) -> str:
    """Read a single entry and build a short blurb."""
    body = entry_path.read_text(encoding="utf-8").splitlines()
    preview = " | ".join(line for line in body if line.strip())[:80]
    return f"{entry_path.name}: {preview}"


def build_snapshot(log_dir: Path) -> List[str]:
    """Produce a list of summaries to glue into a README."""
    summaries = []
    for entry in list_entries(log_dir):
        summaries.append(summarize_entry(entry))
    return summaries
