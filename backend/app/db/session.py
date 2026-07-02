import logging
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings

logger = logging.getLogger(__name__)

# Create the async engine with database connection pooling
# Using standard future=True for SQLAlchemy 2.0 specs
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True if settings.LOG_LEVEL.upper() == "DEBUG" else False,
    future=True,
)

# Create the sessionmaker binded to the async engine
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency generator for injecting database sessions.
    Cleans up session automatically.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception as e:
            logger.exception("Database transaction failed. Rolling back session.")
            await session.rollback()
            raise
        finally:
            await session.close()
