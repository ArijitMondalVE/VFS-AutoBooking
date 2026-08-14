from typing import Any
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.auth import Token
from app.services.auth_service import AuthService

router = APIRouter()

@router.post("/login", response_model=Token)
async def login_access_token(
    db: AsyncSession = Depends(get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    auth_service = AuthService(db)
    token = await auth_service.authenticate(form_data)
    return token

@router.post("/logout")
async def logout() -> Any:
    """
    Logout (in a stateless JWT setup, this is mostly a client-side action,
    but we can provide an endpoint if token blacklisting is added later).
    """
    return {"message": "Successfully logged out"}
