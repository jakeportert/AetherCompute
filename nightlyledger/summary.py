from __future__ import annotations

from collections import Counter
from datetime import date
from itertools import groupby
from typing import Iterable, List

from .models import NightlyEntry


def energy_breakdown(entries: Iterable[NightlyEntry]) -> Counter[str]:
    return Counter(entry.energy for entry in entries)


def recent_focus(entries: Iterable[NightlyEntry], limit: int = 3) -> List[str]:
    return list({note for entry in entries for note in entry.focus_notes})[:limit]


def week_of(entry: NightlyEntry) -> int:
    return entry.entry_date.isocalendar()[1]


def summarize_by_week(entries: List[NightlyEntry]) -> dict[int, List[NightlyEntry]]:
    entries_sorted = sorted(entries, key=lambda entry: entry.entry_date)
    return {
        week: list(group)
        for week, group in groupby(entries_sorted, key=week_of)
    }
