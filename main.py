# Text-based dungeon crawler game.
# Provides operating-system utilities; it is not currently used by the game logic.
import os

#This imports player dictionary from player.py which contains the player's stats, states, and abilities.
from data.player import player

from data.rooms import room_definitions

#This imports the build_rooms function from the room_system.py file, which is responsible for creating the room data structure based on the room definitions.
from systems.room_system import build_rooms



from systems.inventory_system import format_inventory
from systems.command_system import process_command



# Displays every room, its exits, and a marker for the player's location.
#def draw_map():
 ##   print("\nDungeon map ( > marks your location):")
 #   # Walk through the room table to print each room and its connections.
 #   for room_name, room in rooms.items():
  #      # Mark the active room so the player can locate themselves on the map.
  #      marker = ">" if currentroom == room_name else " "
   #     print(f"[{marker} {room_name}]")
    #    # List each exit; rooms without directions are marked as having no exits.
     #   directions = room.get("directions", {})
      #  if directions:
       #     for direction, destination in directions.items():
        #        print(f"  {direction} -> {destination}")
        #else:
         #   print("  no exits")




# Starts the player's inventory empty before the game begins.
inventory = []

# Sets the player's starting location.
currentroom = "Hall"

# Defines each room's exits, available items, and description.
rooms = build_rooms(room_definitions)

# Greet the player and let them leave before starting the game loop.
print("Welcome to the Dungeon Crawler Game!")
if input("Do you want to play (y/n)? ").lower() == "n":
    exit()

# Repeatedly show the current status and process one command at a time.
while True:
    # Display the current inventory, location, health, and level.
    print(f"""
------------------------------
inventory: {format_inventory(inventory)} 
You are in the {currentroom}.
Health: {player["stats"]["health"]}/{player["stats"]["max_health"]} | Level: {player["stats"]["level"]}
    """)
    # Receive a command from the player.
    command = input(">")

    # Send the command to the command system.
    currentroom = process_command(
        command,
        rooms,
        currentroom,
        inventory,
        player
    )
#--------------------------------------------------------


# Planned features for future development:
    #0 - MAking sure to get a grasp off what each part off the code does and how it works. This will help to make sure that the code is easy to understand and maintain.
        # Also making a system on how to add new systems like how to build and connect them with other systems.
        # Grouping the code into User Different , Game state management systems, Item management systems, Room management systems, Player management systems, and Command processing systems.
         
    #1 - Add a save/load feature to preserve the player's progress.
        # Store everything needed to restore the game state, including the player's location, inventory, stats, and the state of each room.
            # This can be done by every saving everly changing list to a file and reading it back when loading the game.
    #2 - Add a command to drop items from the inventory.
        # This will allow the player to remove items from their inventory and place them back into the current room. The dropped item should retain its unique ID and any changes made to its stats or state.


# Possible features to implement later:
# - Add item locations to the room descriptions.
    # - Add diffrent elements of a room like(a rack of weapons, a chest, a table, etc.) and add the ability to interact with them.
# - Add room-specific effects for using items.
# - Add item tags for things that can be used in any room, like healing potions.
# - Add player health and make healing items restore it.
# - Add enemies and use item damage in combat.
# - Add a coordinated map layout for the rooms, so the player can see how they connect.
# - Add a save/load feature to preserve the player's progress.
# - Add a trader or shop where the player can buy and sell items.
# - Add npc characters that can give quests, information, or items to the player.
    # - Let npc's be a kind off player that can move around the map and interact with the player and can decide himself if they should help or harm the player/monster.
# - Add a command to drop items from the inventory.
# - Add a command to rename items in the inventory.
# - Add a function to craft/combine items in the inventory to create new items. Let tools be upgraded.
# - Add a lore system to the game, where the player can find notes, books, or other items that reveal the story of the dungeon and its inhabitants.
# - Add a journal as a item to keep track of the player's progress, quests, and discoveries. It will be a item which can be used to keep track of the quests and notes the player has found. It can also be used to write down the player's own notes and observations. If a journal is dropped the player can only pick up notes and book but can't contain ther information in an acceseble way.
