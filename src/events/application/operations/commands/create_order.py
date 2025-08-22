from datetime import UTC
from uuid import uuid4

from black import datetime

from src.events.application.event_bus import EventBus
from src.events.domain.order.order import Order
from src.events.domain.order.repository import OrderRepository


class CreateOrder:
    def __init__(self, order_repo: OrderRepository, event_bus: EventBus):
        self._order_repo = order_repo
        self._event_bus = event_bus

    def execute(
        self,
    ) -> None:
        now = datetime.now(tz=UTC)
        order = Order.create(order_id=uuid4(), user_id=uuid4(), now=now)
        self._order_repo.add(order)
        self._event_bus.publish(events=order.raise_events())
        # commit
