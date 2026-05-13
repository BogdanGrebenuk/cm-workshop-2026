class BaseEventPlannerException(Exception):
    """Base exception class for eventplanner module"""


class TimeException(BaseEventPlannerException):
    """Base exception for time-related exceptions"""


class LockException(BaseEventPlannerException):
    """Base exception for lock-related exceptions"""


class DuplicateTitleException(BaseEventPlannerException):
    """Exception for slot duplicate title cases"""


class TimeOverlappingException(TimeException):
    """Exception for slot overlapping cases"""


class TimeInconsistencyException(TimeException):
    """Exception for time inconsistency cases"""


class SlotOvertimeException(TimeException):
    """Exception for cases when slot is outside the event timeframe"""


class PlannerMustBeLockedException(LockException):
    """Exception for cases when update attempt was performed on the planner that has no lock registered"""


class PlannerLockedException(LockException):
    """Exception for cases when planner is locked and slot registration is attempted"""

