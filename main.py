"""Bootstrap example demonstrating how to configure and use the eventplanner package.

Typical usage:
1. Create a Redis-backed LockProvider.
2. Pass it to PlannerFactory.
3. Define an Event and use the factory to create a Planner for it.
4. Use the Planner as a context manager to safely register Slots.
"""

import time
from datetime import datetime

import redis

from eventplanner.factory import PlannerFactory
from eventplanner.lock import LockProvider
from eventplanner.models import Event, Slot


def register_slot(planner_, slot, timeout=15):
    """Acquire the planner lock, wait, then register the slot.

    The sleep simulates work done between acquiring the lock and committing
    the slot, demonstrating that concurrent callers are blocked for the
    duration of the context manager.
    """
    with planner_:
        time.sleep(timeout)
        planner_.register_slot(slot)
        print('Done')



if __name__ == '__main__':
    lock_provider = LockProvider(redis_client=redis.Redis(host='localhost', port=6379))
    factory = PlannerFactory(lock_provider=lock_provider)

    event = Event(
        title='Python3 Context Managers Workshop',
        start_dt=datetime.fromisoformat('2026-05-12 12:30:00'),
        end_dt=datetime.fromisoformat('2026-05-12 14:00:00'),
    )

    planner = factory.create(event)

    first_slot = Slot(
        title='Intro',
        start_dt=datetime.fromisoformat('2026-05-12 12:30:00'),
        end_dt=datetime.fromisoformat('2026-05-12 12:45:00'),
    )

    second_slot = Slot(
        title='Practice',
        start_dt=datetime.fromisoformat('2026-05-12 12:45:01'),
        end_dt=datetime.fromisoformat('2026-05-12 14:00:00'),
    )
