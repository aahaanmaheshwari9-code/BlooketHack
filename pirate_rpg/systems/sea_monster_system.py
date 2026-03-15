"""Sea monster encounter and rewards manager."""

from pirate_rpg.core.models import Enemy, Ship


class SeaMonsterSystem:
    MONSTERS = {
        "kraken": Enemy("Kraken of Black Spiral", "sea_monster", 18, 2400, 120, ["phase_1", "tentacle_frenzy", "abyssal_roar"]),
        "sea_serpent": Enemy("Vermis Tidal", "sea_monster", 14, 1700, 95, ["phase_1", "coil_crush"]),
        "armored_leviathan": Enemy("Iron Maw Leviathan", "sea_monster", 22, 3200, 150, ["phase_1", "plating_rush", "cataclysm_dive"]),
    }

    def spawn(self, key: str) -> Enemy:
        if key not in self.MONSTERS:
            raise ValueError("Unknown sea monster.")
        proto = self.MONSTERS[key]
        return Enemy(proto.name, proto.faction, proto.level, proto.health, proto.damage, list(proto.phases), 0)

    def monster_attack_ship(self, monster: Enemy, ship: Ship) -> str:
        ship.sail_integrity -= monster.damage * 0.15
        ship.hull_health -= monster.damage * 0.3
        return f"{monster.name} attacked! Hull and sails heavily damaged."

    def reward_loot(self, monster: Enemy) -> dict:
        return {
            "legendary_material": max(1, monster.level // 8),
            "gold": monster.level * 120,
            "monster_core": 1,
        }
