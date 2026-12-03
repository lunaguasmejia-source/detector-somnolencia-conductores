from collections import deque
from datetime import datetime, timezone
from threading import Lock

MAX_EVENTS = 100


class HistoryStore:
    """Guarda en memoria los eventos de fatiga de la sesión activa."""

    def __init__(self, max_events: int = MAX_EVENTS):
        self._events = deque(maxlen=max_events)  # descarta los más viejos
        self._lock = Lock()  # evita problemas si llegan varias peticiones a la vez

    def add(self, result: dict) -> None:
        event = {
            "timestamp": datetime.now(timezone.utc),
            "eye_state": result["eye_state"],
            "ear_ratio": result["ear_ratio"],
            "mar_ratio": result["mar_ratio"],
            "yawning": result["yawning"],
            "risk_level": result["risk_level"],
            "confidence": result["confidence"],
        }
        with self._lock:
            self._events.append(event)

    def list(self) -> list:
        with self._lock:
            return list(self._events)


history_store = HistoryStore()
