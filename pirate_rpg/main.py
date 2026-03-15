"""Entry point demonstrating the 10 requested systems in sequence.

This is a simulation-friendly prototype, not a graphical game client.
"""

from pirate_rpg.content.lore import CREW_TEMPLATES
from pirate_rpg.core.models import PlayerState, Ship, WeaponType, Personality, WorldState, Enemy, FruitType
from pirate_rpg.systems.ability_system import AbilitySystem
from pirate_rpg.systems.captain_customization import CaptainCustomizationSystem
from pirate_rpg.systems.combat_system import CombatSystem
from pirate_rpg.systems.crew_system import CrewSystem
from pirate_rpg.systems.decision_system import DecisionSystem
from pirate_rpg.systems.enemy_ai import EnemyAI
from pirate_rpg.systems.fruit_system import FruitSystem
from pirate_rpg.systems.naval_combat_system import NavalCombatSystem
from pirate_rpg.systems.procedural_island_generator import ProceduralIslandGenerator
from pirate_rpg.systems.pvp_system import PvPProfile, PvPSystem
from pirate_rpg.systems.quest_system import QuestSystem
from pirate_rpg.systems.sea_monster_system import SeaMonsterSystem
from pirate_rpg.systems.ship_system import ShipSystem
from pirate_rpg.ui.ui_system import UISystem


def run_demo() -> None:
    # Step 2: Captain Creation System
    customizer = CaptainCustomizationSystem()
    captain = customizer.create_captain(
        name="Kael Stormborn",
        gender="non-binary",
        face="scarred",
        hair_style="braided",
        hair_color="silver",
        clothing="navy coat",
        body_type="athletic",
        voice_style="calm",
        personality=Personality.STRATEGIC,
        starting_weapon=WeaponType.SWORD,
    )
    state = PlayerState(captain=captain, ship=Ship("Wandering Crest", 100, 12, 4, 6, 18))
    world = WorldState()

    # Step 3: Player movement and combat
    combat = CombatSystem()
    bandit = Enemy("Bandit Raider", "bandit", 1, 80, 12)
    print(combat.light_attack(state.captain, bandit))

    # Step 4: Ship mechanics and naval combat
    ship_sys = ShipSystem()
    naval = NavalCombatSystem()
    enemy_ship = Ship("Skull Pike", 90, 11, 3, 5, 12)
    print(naval.cannon_barrage(state.ship, enemy_ship))
    ship_sys.repair_ship(state.ship, 10)

    # Step 5: Crew system and crew storylines
    crew_sys = CrewSystem()
    for member in CREW_TEMPLATES[:3]:
        print(crew_sys.recruit(state, member))
    print(crew_sys.progress_personal_quest(state.crew[0]))

    # Step 6: Enemy AI and sea monsters
    ai = EnemyAI()
    monster_sys = SeaMonsterSystem()
    kraken = monster_sys.spawn("kraken")
    print(ai.choose_action(kraken, target_distance=8))
    print(monster_sys.monster_attack_ship(kraken, state.ship))

    # Step 7: Procedural island generator
    island_gen = ProceduralIslandGenerator()
    print(island_gen.generate(seed=7))

    # Step 8: PvP system
    pvp = PvPSystem()
    kael = PvPProfile(state.captain.name, 420, state.bounty, state.reputation)
    rival = PvPProfile("Iria Dreadwake", 405, 300, 30)
    print("PvP winner:", pvp.resolve_duel(kael, rival))

    # Step 9: Captain decision system
    decisions = DecisionSystem()
    print(decisions.apply_decision(state, world, "village_outcome", "help"))

    # Step 10: Main story quest system
    quests = QuestSystem()
    print(quests.complete_chapter(state))
    print("Ending preview:", quests.ending_for_decisions(state))

    # Additional systems: fruit + ability + UI
    fruit = FruitSystem()
    ability = AbilitySystem()
    ui = UISystem()
    print(fruit.consume_fruit(state.captain, FruitType.FIRE))
    ability.unlock_haki(state.captain, "observation")
    print("Ability power:", ability.ability_power(state.captain))
    print(ui.captain_hud(state))


if __name__ == "__main__":
    run_demo()
