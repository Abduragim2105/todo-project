from dataclasses import dataclass, field

from todo.domain.common.exceptions import DomainError
from todo.domain.common.value_objects import ValueObject

MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_BYTES = 72

class PasswordError(DomainError):
    pass

class TooShortPasswordError(PasswordError):
    @property
    def message(self) -> str:
        return f"Password must be at least {MIN_PASSWORD_LENGTH} characters"

class TooLongPasswordError(PasswordError):
    @property
    def message(self) -> str:
        return f"Password must be at most {MAX_PASSWORD_BYTES} bytes"

@dataclass(frozen=True)
class RawPassword(ValueObject):

    value: str = field(repr=False)

    def __post_init__(self) -> None:
        if len(self.value) < MIN_PASSWORD_LENGTH:
            raise TooShortPasswordError

        if len(self.value.encode("utf-8")) > MAX_PASSWORD_BYTES:
            raise TooLongPasswordError
