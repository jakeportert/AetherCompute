from __future__ import annotations

from argparse import ArgumentParser
from datetime import date
from pathlib import Path
from typing import List

from .models import NightlyEntry
from .store import NightlyStore


def _parse_list(value: str) -> List[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Log a nightly freelance entry.")
    parser.add_argument("--date", type=str, default=date.today().isoformat())
    parser.add_argument("--hours", type=float, default=2.0)
    parser.add_argument("--energy", type=str, default="steady")
    parser.add_argument("--focus", type=str, default="", help="Comma separated focus bullet points")
    parser.add_argument("--tasks", type=str, default="", help="Comma separated tasks tackled")
    parser.add_argument("--next", dest="next_steps", type=str, default="")
    parser.add_argument("--storage", type=Path, default=Path("data/nightly.json"))
    return parser


def main(args=None):
    parser = build_parser()
    parsed = parser.parse_args(args)
    entry = NightlyEntry(
        entry_date=date.fromisoformat(parsed.date),
        hours=parsed.hours,
        energy=parsed.energy,
        focus_notes=_parse_list(parsed.focus),
        tasks=_parse_list(parsed.tasks),
        next_steps=parsed.next_steps or None,
    )
    store = NightlyStore(parsed.storage)
    store.append(entry)
    return entry


if __name__ == "__main__":
    main()
