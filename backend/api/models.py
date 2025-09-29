"""Module for models."""

from typing import Optional

from database import Base
from pydantic import BaseModel
from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import mapped_column, relationship


class Team(Base):
    """Team table."""

    __tablename__ = "teams"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    abbreviation = mapped_column(String)
    city = mapped_column(String)


class Player(Base):
    """Player table."""

    __tablename__ = "players"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    team_id = mapped_column(Integer, ForeignKey("teams.id"))
    team = relationship("Team", back_populates="players")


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
