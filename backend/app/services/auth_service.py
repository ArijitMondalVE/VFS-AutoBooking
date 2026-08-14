from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm

from app.schemas.auth import Token
from app.services.user_service import UserService
from app.core.security import verify_password, create_access_token
from app.core.exceptions import InvalidCredentialsException, ForbiddenException

class AuthService:
    def __init__(self, db: AsyncSession):
        self.user_service = UserService(db)

    async def authenticate(self, form_data: OAuth2PasswordRequestForm) -> Token:
        user = await self.user_service.get_user_by_email(form_data.username)
        if not user:
            raise InvalidCredentialsException()
        
        if not verify_password(form_data.password, user.password_hash):
            raise InvalidCredentialsException()
            
        if not user.status:
            raise ForbiddenException(detail="Inactive user")

        access_token = create_access_token(subject=str(user.id))
        return Token(access_token=access_token, token_type="bearer")
