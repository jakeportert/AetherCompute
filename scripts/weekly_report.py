from pathlib import Path

from nightlyledger.store import NightlyStore
from nightlyledger.summary import energy_breakdown, recent_focus


REPORT_PATH = Path("data/nightly.json")


def run_report(path: Path = REPORT_PATH):
    store = NightlyStore(path)
    entries = store.load()
    if not entries:
        return "no entries"

    energy = energy_breakdown(entries)
    focus = recent_focus(entries)
    return {
        "energy": energy,
        "focus": focus,
        "total": len(entries),
    }


if __name__ == "__main__":
    print(run_report())
