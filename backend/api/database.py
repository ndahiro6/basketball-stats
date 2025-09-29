"""Module for postgres database connection."""

import asyncio
import os

from sqlalchemy import ForeignKey, Integer, MetaData, String
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, mapped_column, relationship


class Base(DeclarativeBase):
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(column_0_label)s",
            "uq": "uq_%(table_name)s_%(column_0_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
            "pk": "pk_%(table_name)s",
        }
    )


class Team(Base):
    """Team table."""

    __tablename__ = "teams"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    abbreviation = mapped_column(String)
    city = mapped_column(String)


class Player(Base):
    """Player table."""

    __tablename__ = "players"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    team_id = mapped_column(Integer, ForeignKey("teams.id"))
    team = relationship("Team", back_populates="players")


url = (
    f"postgresql+asyncpg://"
    f"{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('HOST')}:{os.getenv('PORT')}/{os.getenv('DATABASE')}"
)

engine = create_async_engine(url, echo=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def init_db() -> None:
    """Initialize database by creating tables if they don’t exist."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db():
    """Provide a session for dependency injection."""
    async with SessionLocal() as session:
        yield session


if __name__ == "__main__":
    asyncio.run(init_db())
