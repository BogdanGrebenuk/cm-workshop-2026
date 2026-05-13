from dataclasses import dataclass, field
from datetime import datetime

from .exceptions import TimeInconsistencyException


@dataclass
class _EventBase:
    """Shared time-bounded entity with a title, start, and end datetime."""

    title: str
    start_dt: datetime
    end_dt: datetime

    def __post_init__(self):
        """Raise TimeInconsistencyException if start_dt is not before end_dt."""
        if self.start_dt >= self.end_dt:
            raise TimeInconsistencyException(f'"{self.title}" has start date later than end date')


@dataclass
class Slot(_EventBase):
    """A single time block within an event."""


@dataclass
class Event(_EventBase):
    """An event that holds an ordered collection of slots."""

    slots: list[Slot] = field(default_factory=list)
