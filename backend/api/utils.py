"""Module for utils."""

from .models import PlayerStats


def parse_player_info(player_info_dict: dict) -> PlayerStats:
    """Parse player info."""
    return PlayerStats(
        id=player_info_dict["id"],
        name=player_info_dict["name"],
        team=player_info_dict["team"],
        points=player_info_dict["points"],
        rebounds=player_info_dict["rebounds"],
        assists=player_info_dict["assists"],
        steals=player_info_dict["steals"],
        blocks=player_info_dict["blocks"],
        turnovers=player_info_dict["turnovers"],
    )
