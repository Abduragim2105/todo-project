from typing import ClassVar

from todo.domain.common.exceptions import DomainError


class InvalidCredentialsError(DomainError):
    status: ClassVar[int] = 401

    @property
    def message(self) -> str:
        # Одно и то же сообщение для неверного username и неверного пароля
        return "Invalid username or password"
