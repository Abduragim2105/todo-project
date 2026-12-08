from datetime import UTC, datetime
from typing import Self

from todo.domain.common.entities import AggregateRoot
from todo.domain.user.events import (
    UserGmailChanged,
    UserPasswordChanged,
    UserRegistered,
    UserUsernameChanged,
)
from todo.domain.user.value_objects import Gmail, Password, UserID, Username


class User(AggregateRoot):
    def __init__(
        self,
        user_id: UserID,
        username: Username,
        gmail: Gmail,
        password: Password,
        created_at: datetime,
    ) -> None:
        self.user_id = user_id
        self.username = username
        self.gmail = gmail
        self.password = password
        self.created_at = created_at

    @classmethod
    def create(cls, username: Username, gmail: Gmail, password: Password) -> Self:
        user = cls(
            user_id=UserID.create(),
            username=username,
            gmail=gmail,
            password=password,
            created_at=datetime.now(UTC),
        )

        user.record_event(
            UserRegistered(
                user_id=user.user_id.value,
                username=user.username.value,
                gmail=user.gmail.value,
                created_at=user.created_at,
            )
        )

        return user

    def set_username(self, username: Username) -> None:
        self.username = username
        self.record_event(UserUsernameChanged(user_id=self.user_id.value, username=username.value))

    def set_gmail(self, gmail: Gmail) -> None:
        self.gmail = gmail
        self.record_event(UserGmailChanged(user_id=self.user_id.value, gmail=gmail.value))

    def set_password(self, password: Password) -> None:
        self.password = password
        self.record_event(UserPasswordChanged(user_id=self.user_id.value))
