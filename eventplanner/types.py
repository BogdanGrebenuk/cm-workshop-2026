from abc import ABC, abstractmethod

from redis.lock import Lock

from .models import Slot, Event


class AbstractPlanner(ABC):
    """Base interface for all event planners."""

    event: Event

    @abstractmethod
    def register_slot(self, slot: Slot) -> None:
        """Register a slot within the planner's event."""


class LockAwarePlanner(AbstractPlanner):
    """Planner that supports distributed locking via a Redis lock."""

    @property
    @abstractmethod
    def lock(self) -> Lock:
        """Return the lock associated with this planner."""


class AbstractCondition(ABC):
    """Base interface for slot registration conditions."""

    @abstractmethod
    def check(self, planner: AbstractPlanner, slot: Slot) -> None:
        """Validate the slot against the planner's current state.

        Raises an appropriate exception if the condition is not met.
        """
