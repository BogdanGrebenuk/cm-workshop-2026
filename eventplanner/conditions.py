from dataclasses import dataclass, field

from .exceptions import (
    DuplicateTitleException,
    TimeOverlappingException,
    SlotOvertimeException,
    PlannerLockedException, PlannerMustBeLockedException,
)
from .models import Slot
from .types import AbstractCondition, AbstractPlanner, LockAwarePlanner


class UniqueSlotTitleCondition(AbstractCondition):
    """Condition that rejects slots with a title already used in the event."""

    def check(self, planner: AbstractPlanner, slot: Slot) -> None:
        """Raise DuplicateTitleException if a slot with the same title exists."""
        for registered_slot in planner.event.slots:
            if registered_slot.title == slot.title:
                raise DuplicateTitleException(f'"{slot.title}" is already taken.')


class SlotOverlapCondition(AbstractCondition):
    """Condition that rejects slots whose time range overlaps an existing slot."""

    def check(self, planner: AbstractPlanner, slot: Slot) -> None:
        """Raise TimeOverlappingException if the slot overlaps any registered slot."""
        for registered_slot in planner.event.slots:
            if (
                    registered_slot.start_dt <= slot.start_dt <= registered_slot.end_dt
                    or (registered_slot.start_dt <= slot.end_dt <= registered_slot.end_dt)
                ):
                raise TimeOverlappingException(f'Overlap detected for "{slot.title}" slot')


class SlotOvertimeCondition(AbstractCondition):
    """Condition that rejects slots falling outside the event's timeframe."""

    def check(self, planner: AbstractPlanner, slot: Slot) -> None:
        """Raise SlotOvertimeException if the slot exceeds the event boundaries."""
        if slot.start_dt < planner.event.start_dt or slot.end_dt > planner.event.end_dt:
            raise SlotOvertimeException(f'"{slot.title}" is outside the event timeframe')


class PlannerLockCondition(AbstractCondition):
    """Condition that enforces the planner is locked by the current caller."""

    def check(self, planner: LockAwarePlanner, slot: Slot) -> None:
        """Raise an exception if the planner is not locked or locked by another caller."""
        if not planner.lock.locked():
            raise PlannerMustBeLockedException(f'"{planner.event.title}" event must be locked in order to be updated')
        if not planner.lock.owned():
            raise PlannerLockedException(f'Planner for "{planner.event.title}" is locked')


@dataclass
class ConditionChain:
    """An ordered sequence of conditions evaluated before slot registration."""

    conditions: list[AbstractCondition] = field(default_factory=list)

    def check(self, planner: AbstractPlanner, slot: Slot) -> None:
        """Run all conditions in order, stopping at the first failure."""
        for condition in self.conditions:
            condition.check(planner, slot)
