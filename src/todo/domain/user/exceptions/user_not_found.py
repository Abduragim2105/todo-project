from typing import ClassVar
from uuid import UUID

from todo.domain.common.exceptions import DomainError


class UserNotFoundError(DomainError):
    status: ClassVar[int] = 404

    def __init__(self, user_id: UUID) -> None:
        self._user_id = user_id

    @property
    def message(self) -> str:
        return f"User {self._user_id} not found"
