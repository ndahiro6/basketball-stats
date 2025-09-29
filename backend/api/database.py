"""Module for postgres database connection."""

import os
from asyncio import current_task

from sqlalchemy import AsyncAdaptedQueuePool, ForeignKey, Integer, MetaData, String
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_scoped_session,
    async_sessionmaker,
    create_async_engine,
    create_async_pool_from_url,
)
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
    players = relationship("Player", back_populates="team")


class Player(Base):
    """Player table."""

    __tablename__ = "players"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    team_id = mapped_column(Integer, ForeignKey("teams.id"))
    team = relationship("Team", back_populates="players")


DB_URL = (
    f"postgresql+asyncpg://"
    f"{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('HOST')}:{os.getenv('PORT')}/{os.getenv('DATABASE')}"
)

sessionLocal = async_sessionmaker()


class DB:
    AsyncWriterLocal = None  # this is an AsyncSessionMaker object
    AsyncReaderLocal = None  # this is an AsyncSessionMaker object

    @classmethod
    async def get(cls):
        if cls.AsyncWriterLocal is None:
            writer_pool = create_async_pool_from_url(
                DB_URL,
                pool_pre_ping=True,
                pool_size=10,
                max_overflow=10,
                poolclass=AsyncAdaptedQueuePool,
            )

            async_writer = create_async_engine(
                DB_URL,
                pool=writer_pool,
                echo=True,
                execution_options={"isolation_level": "READ COMMITTED"},
            )

            cls.AsyncWriterLocal = async_sessionmaker(
                bind=async_writer,
                autoflush=True,
                expire_on_commit=False,
                future=True,
            )

            reader_pool = create_async_pool_from_url(
                DB_URL,
                pool_pre_ping=True,
                pool_size=10,
                max_overflow=10,
                poolclass=AsyncAdaptedQueuePool,
            )
            async_reader = create_async_engine(
                DB_URL,
                pool=reader_pool,
                execution_options={
                    "isolation_level": "REPEATABLE READ",
                    "postgresql_readonly": True,
                    "postgresql_deferrable": True,
                },
                echo=True,
            )

            cls.AsyncReaderLocal = async_sessionmaker(
                bind=async_reader,
                autoflush=False,
                autobegin=False,
                future=True,
            )
        return cls

    @classmethod
    async def dispose(cls):
        """Close connections cleanly on shutdown"""
        await cls.AsyncReaderLocal.kw["bind"].dispose()
        await cls.AsyncWriterLocal.kw["bind"].dispose()


class Context:
    def __init__(self, begin_writer=True, begin_reader=True, **kwargs):
        self.writer: AsyncSession | None = None
        self.reader: AsyncSession | None = None
        self.begin_writer: bool = begin_writer
        self.begin_reader: bool = begin_reader
        self.request_time = None
        self.extra = kwargs

    def __call__(self):  # NOTE TODO BELOW
        x = Context(self.begin_writer, self.begin_reader, **self.extra)
        x.writer = None
        x.reader = None

        # TODO this lets you add extra things to the context in the
        # dependency injection stage.
        # x.extra.update(...)

        return x

    async def __getitem__(self, key, default=None):
        return self.extra.get(key, default)

    async def __aenter__(self):
        # grab Sessions and start the transaction.
        db = await DB.get()
        self.writer = async_scoped_session(
            db.AsyncWriterLocal,
            scopefunc=current_task,
        )()
        self.reader = async_scoped_session(
            db.AsyncReaderLocal,
            scopefunc=current_task,
        )()
        if self.begin_reader:
            await self.reader.begin()
        if self.begin_writer:
            await self.writer.begin()

        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        # commit or rollback
        if exc_type is not None:
            await self.writer.rollback()
            await self.reader.rollback()
        elif self.begin_writer:
            await self.writer.commit()
            await self.writer.close()  # close session, return connection to pool
        if self.begin_reader:
            await self.reader.rollback()
            await self.reader.close()  # close session, return connection to pool

        if os.environ.get(
            "PYTEST_CURRENT_TEST"
        ):  # prevents ioloop leakage during pytest.
            await self.writer.bind.dispose()
            await self.reader.bind.dispose()

        return False
