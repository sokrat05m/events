from src.events.application.event_bus import EventBus
from src.events.domain.shared.event import DomainEvent
from src.events.infrastructure.event_bus.registry import EventRegistry


class InMemoryEventBus(EventBus):
    def __init__(self, event_registry: EventRegistry):
        self._event_registry = event_registry

    def publish(self, events: list[DomainEvent]) -> None:
        for event in events:
            event_handler = self._event_registry.get_event_handler(
                event_type=type(event)
            )
            event_handler.handle(event=event)
