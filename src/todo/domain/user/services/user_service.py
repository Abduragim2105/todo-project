from todo.domain.user.entities import User
from todo.domain.user.exceptions import (
    GmailTakenError,
    InvalidCredentialsError,
    UsernameTakenError,
    UserNotFoundError,
)
from todo.domain.user.interfaces import IPasswordHasher
from todo.domain.user.repositories import IUserRepository
from todo.domain.user.value_objects import Gmail, RawPassword, UserID, Username


class UserService:
    def __init__(self, repo: IUserRepository, hasher: IPasswordHasher) -> None:
        self._repo = repo
        self._hasher = hasher

    async def register(self, username: str, gmail: str, raw_password: str) -> User:
        username_vo = Username(username)
        gmail_vo = Gmail(gmail)
        raw = RawPassword(raw_password)

        if await self._repo.get_by_username(username_vo):
            raise UsernameTakenError(username)
        if await self._repo.get_by_gmail(gmail_vo):
            raise GmailTakenError(gmail)

        user = User.create(
            username=username_vo,
            gmail=gmail_vo,
            password=await self._hasher.hash(raw),
        )
        await self._repo.add(user)
        return user

    async def authenticate(self, username: str, raw_password: str) -> User:
        user = await self._repo.get_by_username(Username(username))
        if user is None or not await self._hasher.verify(raw_password, user.password):
            raise InvalidCredentialsError
        return user

    async def get(self, user_id: UserID) -> User:
        user = await self._repo.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id.value)
        return user

    async def change_username(self, user_id: UserID, username: str) -> User:
        user = await self.get(user_id)
        username_vo = Username(username)

        if username_vo == user.username:
            return user

        if await self._repo.get_by_username(username_vo):
            raise UsernameTakenError(username)

        user.set_username(username_vo)
        return user

    async def change_gmail(self, user_id: UserID, gmail: str) -> User:
        user = await self.get(user_id)
        gmail_vo = Gmail(gmail)

        if gmail_vo == user.gmail:
            return user

        if await self._repo.get_by_gmail(gmail_vo):
            raise GmailTakenError(gmail_vo.value)

        user.set_gmail(gmail_vo)
        return user

    async def change_password(self, user_id: UserID, raw_password: str) -> User:
        user = await self.get(user_id)
        user.set_password(await self._hasher.hash(RawPassword(raw_password)))
        return user
