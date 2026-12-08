import re
from dataclasses import dataclass

from todo.domain.common.exceptions import DomainError
from todo.domain.common.value_objects import ValueObject

MIN_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 32
USERNAME_PATTERN = re.compile(r"[A-Za-z0-9_]+")

class UsernameError(DomainError):
    pass

class InvalidUsernameLengthError(UsernameError):
    @property
    def message(self) -> str:
        return f"Username must be between {MIN_USERNAME_LENGTH} and {MAX_USERNAME_LENGTH} characters"

class InvalidUsernameCharactersError(UsernameError):
    @property
    def message(self) -> str:
        return "Username may contain only letters, digits and underscores"

@dataclass(frozen=True)
class Username(ValueObject):
    value: str

    def __post_init__(self) -> None:
        if not MIN_USERNAME_LENGTH <= len(self.value) <= MAX_USERNAME_LENGTH:
            raise InvalidUsernameLengthError

        if not USERNAME_PATTERN.fullmatch(self.value):
            raise InvalidUsernameCharactersError
