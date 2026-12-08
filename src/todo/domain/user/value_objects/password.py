from dataclasses import dataclass, field

from todo.domain.common.value_objects import ValueObject

@dataclass(frozen=True)
class Password(ValueObject):
    hashed: str = field(repr=False)
