from abc import ABC, abstractmethod

from todo.domain.user.value_objects import Password, RawPassword


class IPasswordHasher(ABC):
    @abstractmethod
    async def hash(self, raw: RawPassword) -> Password: ...

    @abstractmethod
    async def verify(self, raw: str, password: Password) -> bool: ...