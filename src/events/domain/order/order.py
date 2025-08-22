from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from src.events.domain.order.events import OrderCreatedEvent
from src.events.domain.order.order_status import OrderStatus
from src.events.domain.shared.entity import DomainEntity
from src.events.domain.shared.event import DomainEvent


class OrderLine(DomainEntity):
    product_name: str
    quantity: int
    price: Decimal


@dataclass(kw_only=True)
class Order(DomainEntity):
    user_id: UUID
    status: OrderStatus
    order_lines: list[OrderLine] = field(default_factory=list)
    _events: list[DomainEvent] = field(default_factory=list)

    @classmethod
    def create(
        cls,
        order_id: UUID,
        user_id: UUID,
        now: datetime,
        status: OrderStatus = OrderStatus.NEW,
    ) -> "Order":
        order = cls(
            id=order_id,
            user_id=user_id,
            status=status,
        )
        order.record_event(OrderCreatedEvent(occurred_at=now, order_id=order.id))
        return order

    def record_event(self, event: DomainEvent) -> None:
        self._events.append(event)

    def raise_events(self) -> list[DomainEvent]:
        events = self._events.copy()
        self._events.clear()
        return events
