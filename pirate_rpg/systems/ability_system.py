"""Ability and haki progression systems."""

from pirate_rpg.core.models import Captain


class AbilitySystem:
    """Handles scaling and activation of fruit skills/haki interactions."""

    def ability_power(self, captain: Captain) -> float:
        return 1.0 + (captain.level * 0.08) + (captain.ability_points * 0.05)

    def unlock_haki(self, captain: Captain, branch: str) -> None:
        if branch == "observation":
            captain.haki_observation += 1
        elif branch == "armament":
            captain.haki_armament += 1
        elif branch == "conqueror":
            captain.haki_conqueror += 1
        else:
            raise ValueError(f"Unknown haki branch: {branch}")
