"""Captain decision system with branching impact on loyalty, bounty, and world events."""

from pirate_rpg.core.models import PlayerState, WorldState


class DecisionSystem:
    def apply_decision(self, state: PlayerState, world: WorldState, decision_key: str, option: str) -> str:
        state.decisions[decision_key] = option

        if decision_key == "enemy_captain_fate":
            if option == "spare":
                state.reputation += 20
                for m in state.crew:
                    m.loyalty += 3
                return "Mercy shown. Reputation rises among civilians."
            state.bounty += 120
            world.marine_alert_level += 1
            return "Enemy defeated. Bounty and marine pressure increased."

        if decision_key == "village_outcome":
            if option == "help":
                state.reputation += 30
                world.active_world_events.append("village_alliance")
                return "Village saved and now offers resources."
            state.bounty += 180
            state.reputation -= 25
            world.active_world_events.append("civilian_resentment")
            return "Treasure stolen. Fear spread across nearby islands."

        if decision_key == "marine_fleet_engagement":
            if option == "attack":
                state.bounty += 250
                world.marine_alert_level += 2
                return "Fleet attacked. Major notoriety gained."
            return "Fleet avoided. Safer route maintained."

        return "Decision recorded with no immediate effect."
