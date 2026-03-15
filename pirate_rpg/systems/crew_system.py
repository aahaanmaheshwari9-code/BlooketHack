"""Crew recruitment, loyalty and personal storyline progression."""

from typing import List

from pirate_rpg.core.models import CrewMember, PlayerState


class CrewSystem:
    def recruit(self, state: PlayerState, candidate: CrewMember) -> str:
        if state.ship and len(state.crew) >= state.ship.crew_capacity:
            return "Crew capacity reached. Upgrade ship before recruiting more members."
        candidate.joined = True
        state.crew.append(candidate)
        return f"{candidate.codename} joined as {candidate.role}."

    def adjust_loyalty(self, member: CrewMember, delta: int) -> None:
        member.loyalty = max(0, min(100, member.loyalty + delta))

    def progress_personal_quest(self, member: CrewMember) -> str:
        member.quest_stage += 1
        if member.quest_stage >= 3:
            member.combat_power += 20
            return f"{member.codename}'s storyline completed. New ability unlocked!"
        return f"{member.codename} personal quest advanced to stage {member.quest_stage}."

    def potential_betrayals(self, crew: List[CrewMember]) -> List[str]:
        return [c.codename for c in crew if c.loyalty <= 15]
