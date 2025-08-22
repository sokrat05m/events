from typing import Protocol

from src.events.domain.shared.event import DomainEvent


class EventBus(Protocol):
    def publish(self, events: list[DomainEvent]) -> None: ...
