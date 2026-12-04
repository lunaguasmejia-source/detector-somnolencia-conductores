
from collections import deque
from datetime import datetime, timezone
from threading import Lock

MAX_EVENTS = 100


class HistoryStore:
    """Guarda en memoria los eventos de fatiga de la sesión activa."""

    def __init__(self, max_events: int = MAX_EVENTS):
        self._events = deque(maxlen=max_events)
        self._lock = Lock()

    def add(self, result: dict) -> None:
        event = {
            **result,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

        with self._lock:
            self._events.append(event)

    def list(self) -> list:
        with self._lock:
            return list(self._events)


history_store = HistoryStore()
