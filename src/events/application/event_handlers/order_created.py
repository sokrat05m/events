from src.events.application.event_handlers.event_handler import EventHandler
from src.events.domain.order.events import OrderCreatedEvent


class OrderCreatedEventHandler(EventHandler[OrderCreatedEvent]):
    def handle(self, event: OrderCreatedEvent) -> None:
        print("ORDER CREATED")
