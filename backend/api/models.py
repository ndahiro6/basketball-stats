"""Module for models."""

from typing import Optional

from pydantic import BaseModel


class PlayerStats(BaseModel):
    """Player stats model."""

    id: Optional[int] = None
    name: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    team: str
    team_abbrev: Optional[str] = None
    position: Optional[str] = None
    jersey: Optional[str] = None
    height: Optional[str] = None
    weight: Optional[str] = None
    experience: Optional[int] = None
    points: Optional[float] = None
    rebounds: Optional[float] = None
    assists: Optional[float] = None
    pie: Optional[float] = None
    season: Optional[str] = None
    steals: Optional[float] = None
    blocks: Optional[float] = None
    turnovers: Optional[float] = None
