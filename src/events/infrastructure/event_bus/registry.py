from src.events.application.event_handlers.event_handler import EventHandler
from src.events.application.event_handlers.order_created import OrderCreatedEventHandler
from src.events.domain.order.events import OrderCreatedEvent
from src.events.domain.shared.event import DomainEvent


class EventRegistry:
    def __init__(self):
        self._event_handlers = {}
        self._keys: dict[type[DomainEvent], type[EventHandler]] = {
            OrderCreatedEvent: OrderCreatedEventHandler
        }

    def add_event_handler(
        self,
        event_handler: EventHandler,
    ) -> None:
        self._event_handlers[type(event_handler)] = event_handler

    def get_event_handler(self, event_type: type[DomainEvent]) -> EventHandler:
        event_handler_type = self._keys[event_type]
        return self._event_handlers[event_handler_type]
