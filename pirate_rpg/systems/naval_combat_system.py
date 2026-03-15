"""Naval combat mechanics including cannon exchanges, boarding, and collisions."""

from dataclasses import dataclass

from pirate_rpg.core.models import Ship


@dataclass
class NavalExchangeResult:
    attacker_damage: float
    defender_damage: float
    boarding_success: bool


class NavalCombatSystem:
    def cannon_barrage(self, attacker: Ship, defender: Ship) -> NavalExchangeResult:
        defender_damage = attacker.cannons * 6 - defender.armor * 0.5
        attacker_damage = defender.cannons * 3 - attacker.armor * 0.2

        defender.hull_health -= max(1.0, defender_damage)
        attacker.hull_health -= max(0.0, attacker_damage)
        return NavalExchangeResult(attacker_damage, defender_damage, boarding_success=False)

    def ram_collision(self, attacker: Ship, defender: Ship) -> str:
        defender.hull_health -= attacker.armor * 1.2
        attacker.hull_health -= defender.armor * 0.8
        return "Ships collided in a high-risk ramming maneuver."

    def board_enemy(self, attacker_crew_power: int, defender_crew_power: int) -> bool:
        return attacker_crew_power >= defender_crew_power
