from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.config.config import DATABASE_URL

from app.models.base import Base
from app.models.user import User
from app.models.message import Message
engine = create_async_engine(DATABASE_URL)
session_maker = async_sessionmaker(bind=engine, expire_on_commit=False)

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)