from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional

@dataclass
class NightlyEntry:
    """Represents a logged evening for freelance work."""

    entry_date: date
    hours: float
    energy: str
    focus_notes: List[str] = field(default_factory=list)
    tasks: List[str] = field(default_factory=list)
    next_steps: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "entry_date": self.entry_date.isoformat(),
            "hours": self.hours,
            "energy": self.energy,
            "focus_notes": self.focus_notes,
            "tasks": self.tasks,
            "next_steps": self.next_steps,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            entry_date=date.fromisoformat(data["entry_date"]),
            hours=data.get("hours", 0.0),
            energy=data.get("energy", "neutral"),
            focus_notes=data.get("focus_notes", []),
            tasks=data.get("tasks", []),
            next_steps=data.get("next_steps"),
        )
