"""Player-side combat mechanics.

Includes light/heavy attacks, combos, dodge, block, and special multipliers.
"""

from dataclasses import dataclass

from pirate_rpg.core.models import Captain, Enemy


@dataclass
class CombatResult:
    damage_dealt: float
    enemy_defeated: bool
    note: str


class CombatSystem:
    def _base_damage(self, captain: Captain) -> float:
        weapon_bonus = {
            "sword": 1.2,
            "fists": 1.0,
            "spear": 1.1,
            "gun": 1.15,
        }[captain.starting_weapon.value]
        return (10 + captain.level * 2) * weapon_bonus

    def light_attack(self, captain: Captain, enemy: Enemy) -> CombatResult:
        dmg = self._base_damage(captain)
        enemy.health -= dmg
        return CombatResult(dmg, enemy.health <= 0, "Quick strike landed.")

    def heavy_attack(self, captain: Captain, enemy: Enemy) -> CombatResult:
        dmg = self._base_damage(captain) * 1.7
        enemy.health -= dmg
        return CombatResult(dmg, enemy.health <= 0, "Heavy blow crushed defenses.")

    def combo_attack(self, captain: Captain, enemy: Enemy, hits: int = 3) -> CombatResult:
        dmg = self._base_damage(captain) * (0.75 * hits)
        enemy.health -= dmg
        return CombatResult(dmg, enemy.health <= 0, f"{hits}-hit combo executed.")

    def dodge(self, captain: Captain) -> str:
        captain.stamina = max(0.0, captain.stamina - 8)
        return "Captain dashed to evade incoming damage."

    def block(self, captain: Captain) -> str:
        captain.stamina = max(0.0, captain.stamina - 4)
        return "Captain raised guard to reduce damage."
