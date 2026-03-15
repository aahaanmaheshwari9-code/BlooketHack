"""Core data models shared across systems.

These dataclasses are intentionally engine-agnostic so they can be serialized,
networked, or adapted into an ECS architecture later.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class Personality(str, Enum):
    BRAVE = "brave"
    STRATEGIC = "strategic"
    KIND = "kind"
    RUTHLESS = "ruthless"


class WeaponType(str, Enum):
    SWORD = "sword"
    FISTS = "fists"
    SPEAR = "spear"
    GUN = "gun"


class FruitType(str, Enum):
    NONE = "none"
    FIRE = "fire"
    LIGHTNING = "lightning"
    RUBBER = "rubber"
    ICE = "ice"
    SHADOW = "shadow"


@dataclass
class CaptainAppearance:
    gender: str
    face: str
    hair_style: str
    hair_color: str
    clothing: str
    body_type: str
    voice_style: str


@dataclass
class Captain:
    name: str
    appearance: CaptainAppearance
    personality: Personality
    starting_weapon: WeaponType
    level: int = 1
    health: float = 100.0
    stamina: float = 100.0
    haki_observation: int = 0
    haki_armament: int = 0
    haki_conqueror: int = 0
    fruit: FruitType = FruitType.NONE
    can_swim: bool = True
    ability_points: int = 0


@dataclass
class CrewMember:
    codename: str
    role: str
    backstory: str
    personal_goal: str
    loyalty: int = 50
    combat_power: int = 10
    skill_tags: List[str] = field(default_factory=list)
    quest_stage: int = 0
    joined: bool = False


@dataclass
class Ship:
    name: str
    hull_health: float
    speed: float
    cannons: int
    crew_capacity: int
    armor: float
    sail_integrity: float = 100.0


@dataclass
class PlayerState:
    captain: Captain
    crew: List[CrewMember] = field(default_factory=list)
    ship: Optional[Ship] = None
    bounty: int = 0
    reputation: int = 0
    inventory: Dict[str, int] = field(default_factory=dict)
    chapter: int = 1
    decisions: Dict[str, str] = field(default_factory=dict)


@dataclass
class Enemy:
    name: str
    faction: str
    level: int
    health: float
    damage: float
    phases: List[str] = field(default_factory=lambda: ["phase_1"])
    current_phase: int = 0


@dataclass
class Island:
    name: str
    biome: str
    villages: int
    enemy_camps: int
    treasure_caves: int
    ruins: int
    story_hooks: List[str]


@dataclass
class WorldState:
    islands_discovered: List[str] = field(default_factory=list)
    marine_alert_level: int = 0
    feared_captains: Dict[str, int] = field(default_factory=dict)
    active_world_events: List[str] = field(default_factory=list)
