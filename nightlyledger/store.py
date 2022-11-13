from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .models import NightlyEntry

class NightlyStore:
    """Simple JSON file backend for storing nightly entries."""

    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> List[NightlyEntry]:
        if not self.path.exists():
            return []
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        return [NightlyEntry.from_dict(item) for item in payload]

    def save(self, entries: List[NightlyEntry]):
        data = [entry.to_dict() for entry in entries]
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def append(self, entry: NightlyEntry):
        entries = self.load()
        entries.append(entry)
        self.save(entries)
