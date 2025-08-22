from abc import ABC
from dataclasses import dataclass
from typing import Union
from uuid import UUID


@dataclass(kw_only=True)
class DomainEntity(ABC):
    id: UUID

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other: Union[object, "DomainEntity"]):
        if not isinstance(other, type(self)) or self.id is None:
            return NotImplemented
        return self.id == other.id