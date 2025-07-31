"""Module for routes."""

from fastapi import APIRouter
from nba_api.stats.endpoints import CommonPlayerInfo

from .models import PlayerStats
from .utils import parse_player_info

router = APIRouter()


@router.get("/player-stats/{player_id}")
def get_player_stats(player_id: int) -> PlayerStats:
    """Get player stats."""
    player_info = CommonPlayerInfo(player_id=player_id)
    player_info_dict = player_info.get_dict()
    return parse_player_info(player_info_dict)
