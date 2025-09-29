"""Module for test player info."""

import pytest

from api.routes import get_player_stats


@pytest.mark.asyncio
async def test_parse_player_info():
    """Test parse player info."""
    lebron_stats = get_player_stats(2544)
    assert lebron_stats.id == 2544
    assert lebron_stats.name == "LeBron James"
    assert lebron_stats.team_abbrev == "LAL"
