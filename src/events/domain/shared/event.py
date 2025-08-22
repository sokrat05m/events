from dataclasses import dataclass, field
from uuid import UUID, uuid4

from black import datetime


@dataclass(kw_only=True)
class DomainEvent:
    id: UUID = field(default_factory=uuid4, init=False)
    occurred_at: datetime
