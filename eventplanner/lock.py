import redis
from redis.lock import Lock

from .models import Event


def get_lock_key(event: Event) -> str:
    """Return the Redis key used to lock the given event."""
    return f'event_lock:{event.title}'


class LockProvider:
    """Factory for acquiring Redis locks scoped to a specific event."""

    def __init__(self, redis_client: redis.Redis, timeout=30):
        self.redis_client = redis_client
        self.timeout = timeout

    def get_lock(self, event: Event) -> Lock:
        """Return a non-blocking Redis lock for the given event."""
        key = get_lock_key(event)
        return self.redis_client.lock(key, blocking=False, timeout=self.timeout)
