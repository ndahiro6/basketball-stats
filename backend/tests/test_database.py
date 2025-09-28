"""Module for test database."""

import pytest
from api.database import get_db

@pytest.mark.asyncio
async def test_get_db():
    """Test get db."""
    db = get_db()
    assert db is not None