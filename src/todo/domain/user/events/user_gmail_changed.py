from dataclasses import dataclass
from uuid import UUID

from todo.domain.common.events import Event


@dataclass(frozen=True)
class UserGmailChanged(Event):
    user_id: UUID
    gmail: str
