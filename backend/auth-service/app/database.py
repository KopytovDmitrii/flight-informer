from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import create_engine
import os
from .config import settings # Import settings

# Database configuration - Use in-memory SQLite for testing
DATABASE_URL = settings.database_url

# Determine if using async or sync engine
if ":memory:" in DATABASE_URL and "aiosqlite" not in DATABASE_URL:
    engine = create_engine("sqlite://", echo=True, pool_pre_ping=True)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base = declarative_base()

    def get_db():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()
else:
    engine = create_async_engine(DATABASE_URL, echo=True, pool_pre_ping=True)
    AsyncSessionLocal = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    Base = declarative_base()

    async def get_db():
        async with AsyncSessionLocal() as session:
            yield session
