"""Multiplayer PvP simulation hooks: matchmaking, raids, and leaderboard."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class PvPProfile:
    captain_name: str
    combat_rating: int
    bounty: int
    reputation: int


class PvPSystem:
    def __init__(self) -> None:
        self.leaderboard: Dict[str, int] = {}

    def matchmake(self, profile: PvPProfile, pool: List[PvPProfile]) -> PvPProfile:
        return min(pool, key=lambda p: abs(p.combat_rating - profile.combat_rating))

    def resolve_duel(self, attacker: PvPProfile, defender: PvPProfile) -> str:
        attacker_score = attacker.combat_rating + attacker.reputation
        defender_score = defender.combat_rating + defender.reputation
        winner = attacker if attacker_score >= defender_score else defender

        self.leaderboard[winner.captain_name] = self.leaderboard.get(winner.captain_name, 0) + 200
        return winner.captain_name

    def feared_captains(self, top_n: int = 10) -> List[tuple[str, int]]:
        return sorted(self.leaderboard.items(), key=lambda x: x[1], reverse=True)[:top_n]
