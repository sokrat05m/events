from dataclasses import dataclass

from src.events.domain.shared.entity import DomainEntity


@dataclass(kw_only=True)
class User(DomainEntity):
    email: str