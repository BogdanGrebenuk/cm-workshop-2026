from .conditions import (
    ConditionChain,
    UniqueSlotTitleCondition,
    SlotOverlapCondition,
    SlotOvertimeCondition,
    PlannerLockCondition,
)
from .lock import LockProvider
from .models import Event
from .planner import Planner
from .types import AbstractCondition


class PlannerFactory:
    """Creates fully configured Planner instances for a given event."""

    def __init__(self, lock_provider: LockProvider):
        self.lock_provider = lock_provider

    def create(self, event: Event, conditions: list[AbstractCondition] = None) -> Planner:
        """Build a Planner with a condition chain and a distributed lock.

        Uses the default condition set when no conditions are provided.
        """
        if conditions is None:
            conditions = [
                UniqueSlotTitleCondition(),
                SlotOverlapCondition(),
                SlotOvertimeCondition(),
                PlannerLockCondition(),
            ]

        return Planner(
            event=event,
            condition_chain=ConditionChain(conditions=conditions),
            lock=self.lock_provider.get_lock(event),
        )
