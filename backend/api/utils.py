"""Module for utils."""

from .models import PlayerStats


def parse_player_info(player_info_dict: dict) -> PlayerStats:
    """Parse player info."""
    try:
        common_info = player_info_dict["resultSets"][0]
        headers = common_info["headers"]
        player_row = common_info["rowSet"][0]

        common_dict = dict(zip(headers, player_row))

        stats_info = player_info_dict["resultSets"][1]
        stats_headers = stats_info["headers"]
        stats_row = stats_info["rowSet"][0]

        stats_dict = dict(zip(stats_headers, stats_row))

        # Try to get player ID from common_dict first, then stats_dict
        player_id = common_dict.get("PERSON_ID") or stats_dict.get("PERSON_ID")

        player_stats = PlayerStats(
            id=player_id,
            name=common_dict.get("DISPLAY_FIRST_LAST"),
            first_name=common_dict.get("FIRST_NAME"),
            last_name=common_dict.get("LAST_NAME"),
            points=stats_dict.get("PTS"),
            assists=stats_dict.get("AST"),
            rebounds=stats_dict.get("REB"),
            pie=stats_dict.get("PIE"),
            season=stats_dict.get("TimeFrame"),
            team=common_dict.get("TEAM_NAME"),
            team_abbrev=common_dict.get("TEAM_ABBREVIATION"),
            position=common_dict.get("POSITION"),
            jersey=common_dict.get("JERSEY"),
            height=common_dict.get("HEIGHT"),
            weight=common_dict.get("WEIGHT"),
            experience=common_dict.get("SEASON_EXP"),
        )

        return player_stats
    except (KeyError, IndexError) as e:
        print(f"Error parsing data: {e}")
        return None
