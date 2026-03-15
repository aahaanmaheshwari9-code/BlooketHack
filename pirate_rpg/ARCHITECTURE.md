# Project Folder Structure

```text
pirate_rpg/
├── ARCHITECTURE.md
├── README.md
├── main.py
├── core/
│   └── models.py
├── content/
│   └── lore.py
├── systems/
│   ├── ability_system.py
│   ├── captain_customization.py
│   ├── combat_system.py
│   ├── crew_system.py
│   ├── decision_system.py
│   ├── enemy_ai.py
│   ├── fruit_system.py
│   ├── inventory_system.py
│   ├── naval_combat_system.py
│   ├── player_controller.py
│   ├── procedural_island_generator.py
│   ├── pvp_system.py
│   ├── quest_system.py
│   ├── sea_monster_system.py
│   └── ship_system.py
└── ui/
    └── ui_system.py
```

## System Mapping (Requested Steps)
1. **Project structure**: see tree above.
2. **Captain creation**: `captain_customization.py`.
3. **Movement/combat**: `player_controller.py`, `combat_system.py`.
4. **Ship/naval combat**: `ship_system.py`, `naval_combat_system.py`.
5. **Crew/storylines**: `crew_system.py`, `content/lore.py`.
6. **Enemy AI/sea monsters**: `enemy_ai.py`, `sea_monster_system.py`.
7. **Procedural islands**: `procedural_island_generator.py`.
8. **PvP**: `pvp_system.py`.
9. **Captain decisions**: `decision_system.py`.
10. **Main story quests**: `quest_system.py`.
