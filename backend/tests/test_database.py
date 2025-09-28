"""Module for test database."""

import os
import pytest
from unittest.mock import patch, AsyncMock
from sqlalchemy.exc import SQLAlchemyError
from api.database import get_db, url, engine, SessionLocal, Base

@pytest.mark.asyncio
def test_url_construction_with_env_vars():
    """Test that database URL is correctly constructed from environment variables."""
    expected_url = (
        f"postgresql+asyncpg://"
        f"{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('HOST')}:{os.getenv('PORT')}/{os.getenv('DATABASE')}"
    )
    
    assert url == expected_url
    assert "postgresql+asyncpg://" in url
    assert os.getenv('DB_USERNAME') in url
    assert os.getenv('DB_PASSWORD') in url
    assert os.getenv('HOST') in url
    assert os.getenv('PORT') in url
    assert os.getenv('DATABASE') in url

@pytest.mark.asyncio
def test_engine_creation():
    """Test that SQLAlchemy engine is created successfully."""
    assert engine is not None
    assert hasattr(engine, 'url')
    engine_url = engine.url
    assert engine_url.drivername == "postgresql+asyncpg"
    assert engine_url.username == os.getenv('DB_USERNAME')
    assert engine_url.password == os.getenv('DB_PASSWORD')
    assert engine_url.host == os.getenv('HOST')
    assert engine_url.port == int(os.getenv('PORT'))
    assert engine_url.database == os.getenv('DATABASE')


