from typing import ClassVar

from todo.domain.common.exceptions import DomainError


class UsernameTakenError(DomainError):
    status: ClassVar[int] = 409

    def __init__(self, username: str) -> None:
        self._username = username

    @property
    def message(self) -> str:
        return f"Username {self._username} is already taken"
