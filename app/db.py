from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, declared_attr

from app.constants import DATABASE_URL


class Base(DeclarativeBase):
    """Базовый класс для наименования таблиц."""
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()


engine = create_async_engine(DATABASE_URL)
AsyncSession = async_sessionmaker(engine, expire_on_commit=False)


async def get_async_session():
    """Ассинхронный генератор сессий."""
    async with AsyncSession() as async_session:
        yield async_session
