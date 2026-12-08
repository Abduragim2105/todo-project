from abc import ABC, abstractmethod

from todo.domain.user.entities import User
from todo.domain.user.value_objects import Gmail, UserID, Username


class IUserRepository(ABC):
    @abstractmethod
    async def add(self, user: User) -> None: ...

    @abstractmethod
    async def get_by_id(self, user_id: UserID) -> User | None: ...

    @abstractmethod
    async def get_by_username(self, username: Username) -> User | None: ...

    @abstractmethod
    async def get_by_gmail(self, gmail: Gmail) -> User | None: ...
