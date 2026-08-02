"""Initialize database and create admin user"""
import os
from app.database import Base, engine, SessionLocal
from app.models import User, Project
from app.crud.user import get_user_by_email
from app.crud.user import create_user
from app.schemas.user import UserCreate
from app.config import settings

def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    admin = get_user_by_email(db, email=settings.ADMIN_EMAIL)
    if not admin:
        admin_user = UserCreate(
            email=settings.ADMIN_EMAIL,
            username="admin",
            password=settings.ADMIN_PASSWORD
        )
        create_user(db, user=admin_user, is_admin=True)
        print(f"✅ Admin user created: {settings.ADMIN_EMAIL}")
    else:
        print(f"ℹ️  Admin user already exists: {settings.ADMIN_EMAIL}")

    db.close()
    print("✅ Database initialized successfully")

if __name__ == "__main__":
    init_db()
