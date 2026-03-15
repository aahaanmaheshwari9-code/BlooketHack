"""Fruit acquisition and one-fruit rule enforcement."""

from pirate_rpg.core.models import Captain, FruitType


class FruitSystem:
    """Applies fruit effects, skill tree unlock assumptions, and swim restrictions."""

    def consume_fruit(self, captain: Captain, fruit: FruitType) -> str:
        if captain.fruit != FruitType.NONE:
            raise ValueError("Captain already has a fruit ability. Only one fruit allowed.")
        if fruit == FruitType.NONE:
            raise ValueError("Cannot consume empty fruit type.")

        captain.fruit = fruit
        captain.can_swim = False
        captain.ability_points += 3
        return f"{captain.name} consumed {fruit.value} fruit and awakened new powers."
