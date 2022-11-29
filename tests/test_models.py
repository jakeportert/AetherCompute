from datetime import date

from nightlyledger.models import NightlyEntry


def test_roundtrip_serialization():
    entry = NightlyEntry(
        entry_date=date(2022, 11, 25),
        hours=3.0,
        energy="calm",
        focus_notes=["write", "plan"],
        tasks=["doc", "merge"],
        next_steps="review backlog",
    )
    payload = entry.to_dict()
    recovered = NightlyEntry.from_dict(payload)
    assert recovered == entry
