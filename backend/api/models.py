"""Module for models."""

from pydantic import BaseModel


class PlayerStats(BaseModel):
    """Player stats model."""

    id: int
    name: str
    team: str
    points: int
    rebounds: int
    assists: int
    steals: int
    blocks: int
    turnovers: int
