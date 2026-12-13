# The Ashen Crown — Text-based RPG

## Run
Requires Python 3.10+ and no third-party packages.

    python main.py

## Gameplay
- Explore Brackenford, wilderness and an ancient dungeon.
- Move between locations and use coordinate-based movement inside rooms.
- ASCII maps: @ is you, E enemies, N characters, # walls.
- Turn-based combat, enemy awareness, weapon range, loot and XP.
- Health, mana, stamina, attributes, levels and equipment.
- Persistent inventory items with unique IDs, use effects, dropping and renaming.
- NPC dialogue and schedules, merchant trading, smith crafting and quests.
- Physical field journal, discovered lore and personal notes.
- World time, resting, NPC simulation, events and save/load.

## Commands
    help
    look
    map
    status
    inventory
    journal
    note <text>
    go <direction>
    move <direction>
    get <item>
    drop <item>
    use <item>
    attack [enemy]
    flee
    talk <name>
    quest
    quest accept <id>
    quest complete <id>
    buy <item> [count]
    sell <item> [count]
    recipes
    craft <recipe>
    rest [hours]
    save
    load
    quit

## Campaign
Start in Brackenford. Speak with Mara and accept first_steps. Investigate the woods, find the Archive research note, unlock the coffer and reach the Observatory to recover the Crown shard.

## Architecture
- data/campaign.py: static world, character, item, quest and recipe data.
- systems/rpg_world.py: room construction, coordinates and ASCII rendering.
- systems/rpg_combat.py: tactical combat and enemy AI.
- systems/rpg_actions.py: inventory, effects, quests, trading, crafting and journal.
- systems/rpg_engine.py: game state, time, NPC simulation, events, persistence and command routing.
- main.py: application entry point.

This is a playable first campaign foundation designed for expansion with additional regions, buildings, rooms, NPCs, enemy types and content.