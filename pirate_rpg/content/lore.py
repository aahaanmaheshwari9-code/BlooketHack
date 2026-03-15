"""Original world lore and predefined story islands/crew templates."""

from pirate_rpg.core.models import CrewMember, Island

WORLD_NAME = "The Shattered Current"
FINAL_TREASURE = "The Heart of Tides"

STORY_ISLANDS = [
    Island("Tiller's Rest", "starter", 1, 2, 1, 0, ["chapter_1_tutorial"]),
    Island("Sirocco Dunes", "desert", 2, 3, 2, 1, ["chapter_2_rival" ]),
    Island("Frostwake Shelf", "snow", 2, 2, 1, 2, ["chapter_3_marine_hunt"]),
    Island("Verdant Howl", "jungle", 3, 4, 2, 1, ["chapter_4_recruitment"]),
    Island("Aether Crown", "sky", 1, 3, 1, 2, ["chapter_5_world_expansion"]),
    Island("Bastion Meridian", "marine_fortress", 1, 5, 0, 1, ["endgame_conflict"]),
    Island("Magma Throne", "volcano", 1, 4, 2, 2, ["final_clue"]),
]

CREW_TEMPLATES = [
    CrewMember("Riven", "Swordsman", "Village destroyed by the Red Banner Syndicate.", "Avenge lost homeland.", skill_tags=["duelist", "counter"]),
    CrewMember("Mira", "Navigator", "Inherited fragments of a map linked to the Heart of Tides.", "Find the complete celestial map.", skill_tags=["route_planning", "storm_reading"]),
    CrewMember("Brass", "Sniper", "Former deckhand who fled after surviving a legendary siege.", "Become bravest marksman in the ocean.", skill_tags=["longshot", "trap"]),
    CrewMember("Solenne", "Doctor", "Researcher pursuing a cure for Tideglass Fever.", "Synthesize cure and save coastal towns.", skill_tags=["healing", "antidote"]),
    CrewMember("Goro", "Cook", "Raised in floating markets famous for impossible recipes.", "Discover the greatest ingredients in the world.", skill_tags=["buff_food", "morale"]),
]
