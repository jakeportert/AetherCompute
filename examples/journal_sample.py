from datetime import date, timedelta
from pathlib import Path

from nightlyledger.models import NightlyEntry
from nightlyledger.store import NightlyStore


def build_sample_entries(start: date, count: int):
    for idx in range(count):
        yield NightlyEntry(
            entry_date=start + timedelta(days=idx * 2),
            hours=2.5 + idx * 0.1,
            energy="steady" if idx % 2 == 0 else "rusty",
            focus_notes=["code review", "document"],
            tasks=[f"task {idx}", "refactor"],
            next_steps="check pending sprint board",
        )


def dump_samples(path: Path):
    store = NightlyStore(path)
    for entry in build_sample_entries(date(2022, 11, 10), 3):
        store.append(entry)


def run():
    dump_samples(Path("data/sample-nightly.json"))


if __name__ == "__main__":
    run()
