import asyncio
import sys
from fastapi.security import OAuth2PasswordRequestForm
from app.core.database import AsyncSessionLocal
from app.services.auth_service import AuthService

async def test_auth():
    try:
        async with AsyncSessionLocal() as db:
            form_data = OAuth2PasswordRequestForm(username="admin@vfs.com", password="admin123", scope="", client_id="", client_secret="")
            auth_service = AuthService(db)
            token = await auth_service.authenticate(form_data)
            print(token)
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_auth())
