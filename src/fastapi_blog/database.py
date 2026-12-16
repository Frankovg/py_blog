from pathlib import Path

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

# Anchor the DB to the project root so it does not depend on the working directory
DB_PATH = Path(__file__).resolve().parents[2] / 'blog.db'
SQLALCHEMY_DATABASE_URL = f'sqlite+aiosqlite:///{DB_PATH.as_posix()}'

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
