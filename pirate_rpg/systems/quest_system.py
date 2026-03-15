"""Main story campaign progression and chapter requirements."""

from dataclasses import dataclass
from typing import Dict, List

from pirate_rpg.core.models import PlayerState


@dataclass
class QuestChapter:
    chapter_id: int
    title: str
    objectives: List[str]
    completion_reward: Dict[str, int]


class QuestSystem:
    """Implements a multi-chapter campaign ending that branches by decisions."""

    CAMPAIGN = [
        QuestChapter(1, "The Beginning", ["wake_on_starter_isle", "train_with_retired_pirate", "defeat_bandits", "obtain_first_ship"], {"xp": 300}),
        QuestChapter(2, "First Voyage", ["sail_new_island", "encounter_rivals", "learn_treasure_rumor", "defeat_rival_captain"], {"xp": 500}),
        QuestChapter(3, "Power Awakens", ["discover_power_fruit", "survive_marine_hunt"], {"xp": 650}),
        QuestChapter(4, "Building the Crew", ["recruit_3_specialists", "complete_crew_personal_quest"], {"xp": 800}),
        QuestChapter(5, "The Grand Ocean", ["defeat_sea_monster", "explore_5_islands", "defeat_elite_officer"], {"xp": 1000}),
        QuestChapter(6, "The Legendary Treasure", ["defeat_pirate_lords", "assemble_final_clue", "reach_final_treasure"], {"xp": 2000}),
    ]

    def chapter_for_state(self, state: PlayerState) -> QuestChapter:
        idx = max(0, min(len(self.CAMPAIGN) - 1, state.chapter - 1))
        return self.CAMPAIGN[idx]

    def complete_chapter(self, state: PlayerState) -> str:
        chapter = self.chapter_for_state(state)
        state.captain.level += chapter.completion_reward["xp"] // 250
        state.chapter += 1
        return f"Completed {chapter.title}. Advanced to chapter {state.chapter}."

    def ending_for_decisions(self, state: PlayerState) -> str:
        mercy = state.decisions.get("enemy_captain_fate") == "spare"
        village_helped = state.decisions.get("village_outcome") == "help"
        attacked_marines = state.decisions.get("marine_fleet_engagement") == "attack"

        if mercy and village_helped and not attacked_marines:
            return "Dawnkeeper Ending: You become a liberator who reshapes the seas."
        if attacked_marines and state.bounty > 600:
            return "Tyrant Tide Ending: You seize the Final Treasure through fear and force."
        return "Free Horizon Ending: You claim the treasure and sail into myth."
