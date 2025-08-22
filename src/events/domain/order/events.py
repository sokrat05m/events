from dataclasses import dataclass
from uuid import UUID

from src.events.domain.shared.event import DomainEvent


@dataclass(kw_only=True)
class OrderCreatedEvent(DomainEvent):
    order_id: UUID
