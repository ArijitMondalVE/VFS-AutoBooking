from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.schemas.user import UserCreate
from app.repositories.user_repository import UserRepository
from app.core.exceptions import ResourceAlreadyExistsException

class UserService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def get_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        return await self.repository.get_multi(skip=skip, limit=limit)

    async def get_user_by_id(self, user_id: UUID) -> User | None:
        return await self.repository.get_by_id(user_id)
        
    async def get_user_by_email(self, email: str) -> User | None:
        return await self.repository.get_by_email(email)

    async def create_user(self, user_in: UserCreate) -> User:
        user = await self.repository.get_by_email(user_in.email)
        if user:
            raise ResourceAlreadyExistsException(resource="User with this email")
        return await self.repository.create(user_in)
