from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from todo.domain.common.events import Event


@dataclass(frozen=True)
class UserRegistered(Event):
    user_id: UUID
    username: str
    gmail: str
    created_at: datetime
