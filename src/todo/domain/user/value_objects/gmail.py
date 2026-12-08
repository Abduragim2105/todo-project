import re
from dataclasses import dataclass

from todo.domain.common.exceptions import DomainError
from todo.domain.common.value_objects import ValueObject

GMAIL_PATTERN = re.compile(r"[a-z0-9._+-]+@gmail\.com")

class GmailError(DomainError):
    pass

class InvalidGmailError(GmailError):
    @property
    def message(self) -> str:
        return "Gmail must be a valid @gmail.com address"

@dataclass(frozen=True)
class Gmail(ValueObject):
    value: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "value", self.value.strip().lower())

        if not GMAIL_PATTERN.fullmatch(self.value):
            raise InvalidGmailError
