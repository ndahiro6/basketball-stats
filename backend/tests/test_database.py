"""Module for test database."""

import os

import pytest

from api.database import DB, DB_URL


@pytest.mark.asyncio
async def test_url_construction_with_env_vars():
    """Test that database URL is correctly constructed from environment variables."""
    expected_url = (
        f"postgresql+asyncpg://"
        f"{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('HOST')}:{os.getenv('PORT')}/{os.getenv('DATABASE')}"
    )
    
    assert DB_URL == expected_url
    assert "postgresql+asyncpg://" in DB_URL
    assert os.getenv('DB_USERNAME') in DB_URL
    assert os.getenv('DB_PASSWORD') in DB_URL
    assert os.getenv('HOST') in DB_URL
    assert os.getenv('PORT') in DB_URL
    assert os.getenv('DATABASE') in DB_URL


@pytest.mark.asyncio
async def test_engine_creation():
    """Test that SQLAlchemy async engines are created successfully."""
    db = await DB.get()
    
    assert db.AsyncWriterLocal is not None
    assert db.AsyncReaderLocal is not None
    
    # Get the engines from the sessionmakers
    writer_engine = db.AsyncWriterLocal.kw["bind"]
    reader_engine = db.AsyncReaderLocal.kw["bind"]
    
    assert writer_engine is not None
    assert reader_engine is not None
    
    # Test writer engine URL
    writer_url = writer_engine.url
    assert writer_url.drivername == "postgresql+asyncpg"
    assert writer_url.username == os.getenv('DB_USERNAME')
    assert writer_url.password == os.getenv('DB_PASSWORD')
    assert writer_url.host == os.getenv('HOST')
    assert writer_url.port == int(os.getenv('PORT'))
    assert writer_url.database == os.getenv('DATABASE')
    
    # Test reader engine URL
    reader_url = reader_engine.url
    assert reader_url.drivername == "postgresql+asyncpg"
    assert reader_url.username == os.getenv('DB_USERNAME')
    assert reader_url.password == os.getenv('DB_PASSWORD')
    assert reader_url.host == os.getenv('HOST')
    assert reader_url.port == int(os.getenv('PORT'))
    assert reader_url.database == os.getenv('DATABASE')


