"""Helpers for storing personal session notes."""
from dataclasses import dataclass
from datetime import datetime
from typing import List

@dataclass
class LogEntry:
    date: datetime
    focus: str
    duration_minutes: int
    notes: str

class LogKeeper:
    """In-memory log keeper for after-hours sprints."""

    def __init__(self) -> None:
        self.entries: List[LogEntry] = []

    def add_entry(self, focus: str, duration_minutes: int, notes: str) -> None:
        entry = LogEntry(datetime.utcnow(), focus, duration_minutes, notes)
        self.entries.append(entry)

    def summary(self) -> List[str]:
        return [f"{entry.date.isoformat()} | {entry.focus} | {entry.duration_minutes} min" for entry in self.entries]
