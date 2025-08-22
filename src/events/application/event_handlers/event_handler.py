from typing import Protocol

from src.events.domain.shared.event import DomainEvent


class EventHandler[E: DomainEvent](Protocol):
    def handle(self, event: E) -> None: ...
