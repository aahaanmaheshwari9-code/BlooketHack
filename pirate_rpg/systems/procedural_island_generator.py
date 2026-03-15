"""Procedural island generation for fresh exploration loops."""

import random
from typing import List

from pirate_rpg.core.models import Island


class ProceduralIslandGenerator:
    BIOMES = ["desert", "snow", "jungle", "sky", "volcano", "coral"]
    PREFIX = ["Storm", "Dawn", "Ash", "Azure", "Ivory", "Rift", "Ember"]
    SUFFIX = ["Atoll", "Reach", "Haven", "Spire", "Cove", "Bastion", "Drift"]

    def generate(self, seed: int | None = None) -> Island:
        if seed is not None:
            random.seed(seed)

        name = f"{random.choice(self.PREFIX)} {random.choice(self.SUFFIX)}"
        biome = random.choice(self.BIOMES)
        villages = random.randint(1, 4)
        enemy_camps = random.randint(1, 5)
        treasure_caves = random.randint(0, 3)
        ruins = random.randint(0, 2)
        hooks: List[str] = [
            "rumor_of_final_treasure_clue",
            "missing_crew_report",
            "marine_supply_cache",
        ]
        random.shuffle(hooks)

        return Island(name, biome, villages, enemy_camps, treasure_caves, ruins, hooks[:2])
