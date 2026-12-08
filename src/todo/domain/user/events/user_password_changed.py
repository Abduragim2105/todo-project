from dataclasses import dataclass
from uuid import UUID

from todo.domain.common.events import Event


@dataclass(frozen=True)
class UserPasswordChanged(Event):
    user_id: UUID
