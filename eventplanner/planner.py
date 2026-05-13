from redis.lock import Lock

from .conditions import ConditionChain
from .exceptions import PlannerLockedException
from .models import Event, Slot
from .types import LockAwarePlanner


class Planner(LockAwarePlanner):
    """Concrete event planner with distributed lock support.

    Intended to be used as a context manager. Acquiring the context manager
    locks the planner so no concurrent caller can register slots simultaneously.
    """

    def __init__(self, event: Event, condition_chain: ConditionChain, lock: Lock):
        self.event = event
        self.condition_chain = condition_chain
        self._lock = lock

    @property
    def lock(self) -> Lock:
        """Return the Redis lock bound to this planner's event."""
        return self._lock

    def __enter__(self) -> 'Planner':
        """Acquire the lock, raising PlannerLockedException if already held."""
        acquired = self.lock.acquire(blocking=False)
        if not acquired:
            raise PlannerLockedException(f'Planner for {self.event.title} is locked.')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Release the lock regardless of whether an exception occurred."""
        self.lock.release()

    def register_slot(self, slot: Slot) -> None:
        """Validate and append a slot to the event after passing all conditions."""
        self.condition_chain.check(self, slot)
        self.event.slots.append(slot)
