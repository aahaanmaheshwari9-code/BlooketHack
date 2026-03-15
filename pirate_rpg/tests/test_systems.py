import unittest

from pirate_rpg.core.models import FruitType, Personality, WeaponType, PlayerState, Ship, WorldState
from pirate_rpg.systems.captain_customization import CaptainCustomizationSystem
from pirate_rpg.systems.decision_system import DecisionSystem
from pirate_rpg.systems.fruit_system import FruitSystem
from pirate_rpg.systems.procedural_island_generator import ProceduralIslandGenerator
from pirate_rpg.systems.quest_system import QuestSystem


class TestSystems(unittest.TestCase):
    def setUp(self):
        self.captain = CaptainCustomizationSystem().create_captain(
            "Test", "x", "plain", "short", "black", "coat", "lean", "soft", Personality.BRAVE, WeaponType.SWORD
        )
        self.state = PlayerState(captain=self.captain, ship=Ship("Skiff", 100, 10, 2, 3, 10))

    def test_fruit_one_rule(self):
        fruit = FruitSystem()
        fruit.consume_fruit(self.captain, FruitType.ICE)
        self.assertEqual(self.captain.fruit, FruitType.ICE)
        with self.assertRaises(ValueError):
            fruit.consume_fruit(self.captain, FruitType.FIRE)

    def test_decision_impact(self):
        world = WorldState()
        DecisionSystem().apply_decision(self.state, world, "village_outcome", "help")
        self.assertGreater(self.state.reputation, 0)
        self.assertIn("village_alliance", world.active_world_events)

    def test_island_gen_seeded(self):
        i1 = ProceduralIslandGenerator().generate(seed=5)
        i2 = ProceduralIslandGenerator().generate(seed=5)
        self.assertEqual(i1.name, i2.name)

    def test_chapter_progress(self):
        result = QuestSystem().complete_chapter(self.state)
        self.assertIn("Advanced", result)
        self.assertEqual(self.state.chapter, 2)


if __name__ == "__main__":
    unittest.main()
