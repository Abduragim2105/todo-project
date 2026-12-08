from dataclasses import dataclass
from uuid import UUID

from todo.domain.common.events import Event


@dataclass(frozen=True)
class UserUsernameChanged(Event):
    user_id: UUID
    username: str
