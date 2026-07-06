from typing import Any, Callable, Dict, List

class SystemEvents:
    SYSTEM_STARTED = "system.started"
    SYSTEM_SHUTDOWN = "system.shutdown"
    VOICE_STARTED = "voice.started"
    VOICE_FINISHED = "voice.finished"
    SKILL_EXECUTED = "skill.executed"
    PROVIDER_LOADED = "provider.loaded"

class EventBus:
    """Event bus for pub/sub architecture."""
    def __init__(self):
        self._subscribers: Dict[str, List[Callable[..., Any]]] = {}

    def subscribe(self, event_type: str, callback: Callable[..., Any] | None = None) -> Any:
        def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
            if event_type not in self._subscribers:
                self._subscribers[event_type] = []
            self._subscribers[event_type].append(func)
            return func

        if callback is not None:
            decorator(callback)
            return None
        return decorator

    def publish(self, event_type: str, *args: Any, **kwargs: Any) -> None:
        if event_type in self._subscribers:
            for callback in self._subscribers[event_type]:
                callback(*args, **kwargs)
