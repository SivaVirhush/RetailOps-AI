from datetime import datetime, timezone
from typing import Any, TypedDict


class TraceEvent(TypedDict):
    order: int
    timestamp: str
    actor: str
    message: str


def add_trace(state: dict[str, Any], actor: str, message: str) -> None:
    traces = state.setdefault("traces", [])
    event = {
        "order": len(traces) + 1,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": actor,
        "message": message,
    }
    traces.append(event)
    queue = state.get("_trace_queue")
    if queue is not None:
        queue.put_nowait(event)
