import asyncio
from app.core.database import AsyncSessionLocal
from app.models.user import User, UserRole
from app.core.security import get_password_hash

async def seed_admin():
    async with AsyncSessionLocal() as db:
        # Check if admin already exists
        # To avoid complex imports for this simple script, we just execute raw SQL or use basic SQLAlchemy
        from sqlalchemy import select
        
        result = await db.execute(select(User).filter(User.email == "admin@vfs.com"))
        user = result.scalars().first()
        
        if user:
            print("Admin user already exists!")
            return
            
        print("Creating admin user...")
        admin = User(
            name="System Admin",
            email="admin@vfs.com",
            password_hash=get_password_hash("admin123"),
            role=UserRole.ADMIN,
            status=True
        )
        
        db.add(admin)
        await db.commit()
        print("Admin user created successfully! Email: admin@vfs.com | Password: admin123")

if __name__ == "__main__":
    asyncio.run(seed_admin())
