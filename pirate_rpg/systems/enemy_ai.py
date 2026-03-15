"""Enemy AI behavior states and boss phase transitions."""

from pirate_rpg.core.models import Enemy


class EnemyAI:
    def choose_action(self, enemy: Enemy, target_distance: float) -> str:
        if target_distance > 12:
            return "close_gap"
        if enemy.health < 0.35 * (enemy.level * 100):
            return "special_attack"
        return "basic_attack"

    def update_phase(self, enemy: Enemy) -> str:
        thresholds = [0.65, 0.35]
        max_health_estimate = enemy.level * 100
        ratio = enemy.health / max_health_estimate
        if enemy.current_phase < len(thresholds) and ratio <= thresholds[enemy.current_phase]:
            enemy.current_phase += 1
            return f"{enemy.name} entered {enemy.phases[min(enemy.current_phase, len(enemy.phases)-1)]}!"
        return "No phase change."
