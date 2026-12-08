from typing import ClassVar

from todo.domain.common.exceptions import DomainError


class GmailTakenError(DomainError):
    status: ClassVar[int] = 409

    def __init__(self, gmail: str) -> None:
        self._gmail = gmail

    @property
    def message(self) -> str:
        return f"Gmail {self._gmail} is already registered"
