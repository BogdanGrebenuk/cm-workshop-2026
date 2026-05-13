# eventplanner

A Python package demonstrating the use of **context managers** for distributed locking, built around an event slot registration system backed by Redis.

## What's inside

```
eventplanner/
├── models.py       # Event and Slot dataclasses
├── types.py        # AbstractPlanner, LockAwarePlanner, AbstractCondition
├── conditions.py   # Concrete conditions + ConditionChain
├── planner.py      # Planner — context manager implementation
├── factory.py      # PlannerFactory — wires everything together
├── lock.py         # LockProvider — Redis lock factory
└── exceptions.py   # Exception hierarchy
main.py             # Bootstrap example
```

**Core concepts:**

- `AbstractPlanner` — base interface for registering slots into an event
- `LockAwarePlanner` — extends `AbstractPlanner` with a distributed Redis lock
- `Planner` — concrete implementation; acts as a context manager that acquires the lock on `__enter__` and releases it on `__exit__`
- `ConditionChain` — runs an ordered list of `AbstractCondition` checks before each slot is registered (unique title, no overlap, within event timeframe, lock ownership)
- `PlannerFactory` — assembles a ready-to-use `Planner` for a given event

## Pre-requirements

- Python 3.9+
- Docker (for Redis)

## Setup

**1. Start Redis**

```bash
docker compose up -d
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## How to test it

The example in `main.py` demonstrates the distributed lock in action. Run it in two separate terminals using the interactive flag (`-i`) so you can call functions manually after the module loads.

**Terminal 1 — acquire the lock and hold it for 10 seconds**

```bash
.venv/bin/python -i main.py
```

```python
>>> register_slot(planner, first_slot, timeout=10)
```

**Terminal 2 — immediately attempt the same while Terminal 1 holds the lock**

Open a second terminal and run the same command before Terminal 1 finishes:

```bash
.venv/bin/python -i main.py
```

```python
>>> register_slot(planner, first_slot, timeout=0)
```

**Expected result in Terminal 2:**

```
eventplanner.exceptions.PlannerLockedException: Planner for Python3 Context Managers Workshop is locked.
```

Terminal 2 fails immediately because the `Planner` context manager cannot acquire the Redis lock — it is still held by Terminal 1. Once Terminal 1 completes and releases the lock, subsequent calls from any terminal will succeed.
