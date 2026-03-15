"""Ship progression and maintenance mechanics."""

from pirate_rpg.core.models import Ship


class ShipSystem:
    def repair_ship(self, ship: Ship, amount: float) -> None:
        ship.hull_health = min(100.0, ship.hull_health + amount)
        ship.sail_integrity = min(100.0, ship.sail_integrity + amount * 0.7)

    def upgrade_cannons(self, ship: Ship, levels: int = 1) -> None:
        ship.cannons += levels

    def upgrade_armor(self, ship: Ship, amount: float) -> None:
        ship.armor += amount

    def upgrade_sails(self, ship: Ship, amount: float) -> None:
        ship.speed += amount
