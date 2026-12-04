# Text-based dungeon crawler game.
# Provides operating-system utilities; it is not currently used by the game logic.
import os

# Defines the reusable properties for each kind of item in the game.
# Each item name maps to its effects, stats, condition, enchantments, and tags.
item_templates =    {
                        "chainsaw": {
                                    "use_effect": "You start the chainsaw.",
                                    "stats": {"damage": 25, "durability": 80},
                                    "state": "working",
                                    "enchantments": [],
                                    "tags": []
                                    },
                        "club":     {
                                    "use_effect": "You swing the club.",
                                    "stats": {"damage": 8, "durability": 50},
                                    "state": "worn",
                                    "enchantments": [],
                                    "tags": []
                                    },
                        "map":      {
                                    "use_effect": "You unfold the map.",
                                    "stats": {},
                                    "state": "usable",
                                    "enchantments": [],
                                    "tags": []
                                    }
                    }

# Tracks the next unique ID to assign to a created item instance.
next_item_id = 1


def build_rooms(room_definitions):
    rooms = {}

    for room_name, definition in room_definitions.items():

        # Create a new room.
        room = {
            "directions": definition["directions"].copy(),
            "items": [],
            "description": definition["description"]
        }

        # Instantiate every item belonging to this room.
        for item_name in definition["items"]:
            item_instance = create_item(item_name)
            room["items"].append(item_instance)

        # Add the completed room to the dungeon.
        rooms[room_name] = room

    return rooms

# Creates an item instance from its template, with optional per-instance stat overrides.
def create_item(item_name, stats=None):
    global next_item_id

    # Look up the base properties that all copies of this item share.
    template = item_templates[item_name]
    # Store separate copies of mutable template values so items can vary independently.
    item_stats = template["stats"].copy()
    if stats is not None:
        item_stats.update(stats)

    item = {
        "id": next_item_id,
        "name": item_name,
        "use_effect": template["use_effect"],
        "stats": item_stats,
        "state": template["state"],
        "enchantments": template["enchantments"].copy(),
        "tags": template["tags"].copy()
    }
    # Reserve the ID for this item and advance the counter for the next one.
    next_item_id += 1
    return item


# Returns a copy number only for selecting among currently owned duplicates.
# The number is calculated dynamically and is never stored on the item.
def get_copy_number(item):
    matching_items = [
        owned_item for owned_item in inventory
        if owned_item["name"] == item["name"]
    ]
    if len(matching_items) == 1:
        return None

    for copy_number, owned_item in enumerate(matching_items, start=1):
        if owned_item is item:
            return copy_number
    return None


# Formats the inventory, showing copy numbers only for duplicate item names.
def format_inventory():
    # Show an empty bracket pair when the player owns no items.
    if not inventory:
        return "[ ]"

    labels = []
    for item in inventory:
        name = item["name"]
        copy_number = get_copy_number(item)
        if copy_number is not None:
            name = f"{name} {copy_number}"
        labels.append(name)

    return "[" + ", ".join(labels) + "]"


# Finds an inventory item by name and, when needed, its copy number.
def select_inventory_item(item_spec, action):
    # Treat a final numeric word as the requested copy number.
    parts = item_spec.rsplit(" ", 1)
    item_name = parts[0].strip().lower()
    copy_number = None
    if len(parts) == 2 and parts[1].isdigit():
        copy_number = int(parts[1])

    # Limit selection to owned copies whose names match the requested item.
    matching_items = [
        item for item in inventory if item["name"] == item_name
    ]
    # Stop when the requested item is not in the inventory.
    if not matching_items:
        print(f"You don't have a {item_name} in your inventory.")
        return None

    # Require a copy number if more than one matching item is owned.
    if copy_number is None:
        if len(matching_items) > 1:
            # Show valid commands so the player can choose a specific copy.
            choices = ", ".join(
                f"{action} {item_name} {get_copy_number(item)}"
                for item in matching_items
            )
            print(f"Please specify which {item_name} to {action}: {choices}.")
            return None
        # A name alone is sufficient when there is only one matching copy.
        return matching_items[0]

    # Copy numbers do not apply while only one kind of this item is owned.
    if len(matching_items) == 1:
        print(f"No copy number is needed for {item_name}.")
        return matching_items[0]

    # Return the matching numbered copy if it exists.
    for item in matching_items:
        if get_copy_number(item) == copy_number:
            return item

    # Report valid copy numbers when the requested number is not owned.
    available_numbers = ", ".join(
        str(get_copy_number(item)) for item in matching_items
    )
    print(
        f"You don't have {item_name} {copy_number} in your inventory. "
        f"Available numbers: {available_numbers}."
    )
    return None



# Picks up an item instance from the current room and adds it to the inventory.
def get(item):
    room_items = rooms[currentroom]["items"]
    # Find the existing item instance in the room.
    item_instance = next(
        (room_item for room_item in room_items if room_item["name"] == item),
        None
    )
    if item_instance is None:
        print(f"{item} is not in this room.")
        return

    # Move the instance into the inventory so its ID and stats are preserved.
    inventory.append(item_instance)
    room_items.remove(item_instance)
    item_label = item
    copy_number = get_copy_number(item_instance)
    if copy_number is not None:
        item_label = f"{item} {copy_number}"
    print(f"{item_label} has been added to your inventory.")


# Moves the player to the connected room when the requested exit exists.
def go(direction):
    global currentroom
    global rooms
    # Check the current room's direction table before changing location.
    if direction in rooms[currentroom]["directions"]:
        currentroom = rooms[currentroom]["directions"][direction]
        print(f"You are now in the {currentroom}.")
    else:
        print(f"You can't go {direction} from here.")

# Uses the chosen inventory item and performs any item-specific action.
def use(item_spec):
    # Resolve the name/number to one owned item; duplicated names need a number.
    item_instance = select_inventory_item(item_spec, "use")
    if item_instance:
        # Print the item's effect text.
        print(item_instance["use_effect"])
        # The map item has an additional action that displays the dungeon layout.
        if item_instance["name"] == "map":
            draw_map()


# Displays every room, its exits, and a marker for the player's location.
def draw_map():
    print("\nDungeon map ( > marks your location):")
    # Walk through the room table to print each room and its connections.
    for room_name, room in rooms.items():
        # Mark the active room so the player can locate themselves on the map.
        marker = ">" if currentroom == room_name else " "
        print(f"[{marker} {room_name}]")
        # List each exit; rooms without directions are marked as having no exits.
        directions = room.get("directions", {})
        if directions:
            for direction, destination in directions.items():
                print(f"  {direction} -> {destination}")
        else:
            print("  no exits")


# Shows the current room's description, available items, and exits.
def inspect_room():
    # Read the room record using the player's current location.
    room = rooms[currentroom]
    print(f"\n{currentroom}: {room['description']}")

    # List items that can be picked up, or explain that the room is empty.
    if room["items"]:
        print(f"Items here: {', '.join(item['name'] for item in room['items'])}")
    else:
        print("There are no items here.")

    # Display the available direction names.
    print(f"Exits: {', '.join(room['directions'])}")


# Displays the player's current location, stats, conditions, and abilities.
def inspect_player():
    print("\nPlayer:")
    print(f"Location: {currentroom}")
    print("Stats:")
    # Convert stat keys like max_health into readable labels.
    for stat, value in player["stats"].items():
        print(f"  {stat.replace('_', ' ').title()}: {value}")

    # Join list values for display, using None when either list is empty.
    states = ", ".join(player["states"]) if player["states"] else "None"
    abilities = ", ".join(player["abilities"]) if player["abilities"] else "None"
    print(f"States: {states}")
    print(f"Abilities: {abilities}")


# Shows the details of the selected item copy in the player's inventory.
def inspect_item(item_spec):
    # Resolve the requested item and copy number using the shared selector.
    item_data = select_inventory_item(item_spec, "inspect")

    # The selector already reports why it could not find a matching item.
    if item_data is None:
        return

    # Include the copy number in the heading only when this item has duplicates.
    item_label = item_data["name"].title()
    copy_number = get_copy_number(item_data)
    if copy_number is not None:
        item_label = f"{item_label} {copy_number}"
    print(f"\n{item_label}:")
    print(f"Use: {item_data['use_effect']}")
    print(f"Stats: {item_data['stats'] or 'None'}")
    print(f"State: {item_data['state']}")
    print(f"Enchantments: {', '.join(item_data['enchantments']) or 'None'}")
    print(f"Tags: {', '.join(item_data['tags']) or 'None'}")


# Starts the player's inventory empty before the game begins.
inventory = []

# Stores player attributes separately from the player's inventory.
player = {
    "stats": {
        "health": 100,
        "max_health": 100,
        "level": 1,
        "experience": 0,
        "strength": 10,
        "defense": 0,
        "gold": 0
    },
    "states": ["Healthy"],
    "abilities": ["Explore rooms", "Use items", "Read maps"]
}

# Sets the player's starting location.
currentroom = "Hall"

# Defines each room's exits, available items, and description.
rooms = {
           "Hall"   :   {
                        "directions": {"south": "Kitchen", "north": "Dining Room", "east": "Dining Room"},
                        "items" : [
                            "chainsaw",
                            "club",
                            "map",
                            "chainsaw"
                        ],
                        "description": "A dusty hall with doors leading in two directions."
                        },
           "Kitchen":   {
                        "directions": {"north": "Hall"},
                        "items" : [],
                        "description": "An old kitchen with a cold fireplace."
                        },
           "Dining Room":   {
                        "directions": {"south": "Hall"},
                        "items" : [],
                        "description": "A quiet dining room with a long wooden table."
                        },
        }

# Greet the player and let them leave before starting the game loop.
print("Welcome to the Dungeon Crawler Game!")
if input("Do you want to play (y/n)? ").lower() == "n":
    exit()

# Repeatedly show the current status and process one command at a time.
while True:
    # Display the current inventory, location, health, and level.
    print(f"""
------------------------------
inventory: {format_inventory()} 
You are in the {currentroom}.
Health: {player["stats"]["health"]}/{player["stats"]["max_health"]} | Level: {player["stats"]["level"]}
    """)
# Split the command into its verb and any remaining arguments.
    move = input(">")
    move = move.strip().split(" ", 1)        

# Pick up an item, requiring a name after the get command.
    if move[0].lower() == "get":
        if len(move) > 1 and move[1].strip():
            get(move[1].strip())
        else:
            print("Please specify an item to get.")
    
# Travel through an exit, requiring a direction after the go command.
    elif move[0].lower() == "go":
        if len(move) > 1 and move[1].strip():
            go(move[1].strip())
        else:
            print("Please specify a direction to go.")

# Use an owned item; a copy number is needed when several copies match.
    elif move[0].lower() == "use":
        if len(move) > 1 and move[1].strip():
            use(move[1].strip())
        else:
            print("Please specify an item to use.")

# Inspect the room, player, or an item from the inventory.
    elif move[0].lower() == "inspect":
    # Require a target after the inspect command.
        if len(move) < 2 or not move[1].strip():
            print("Use 'inspect <item>', 'inspect room', or 'inspect player'.")
    # Route reserved targets to their dedicated inspection functions.
        elif move[1].strip().lower() == "room":
            inspect_room()
        elif move[1].strip().lower() in ("player", "stats"):
            inspect_player()
    # Only template names are dispatched to the item inspection function.
        else:
            item_spec = move[1].strip()
            item_name = item_spec.rsplit(" ", 1)[0].strip().lower()
            if item_spec.lower() in item_templates:
                inspect_item(item_spec)
            elif item_name in item_templates:
                inspect_item(item_spec)
            else:
                print(f"{item_spec} is not a valid item, room, or player. Use 'inspect <item>', 'inspect room', or 'inspect player'.")

# Print a summary of the commands the player can enter.
    elif move[0].lower() == "help":
        print("""
Available commands:
- get <item>: Pick up an item.
- go <direction>: Move in a specific direction.
- use <item> [number]: Use an item from your inventory.
- inspect <item> [number]: View an item's details.
- inspect room: Look around the current room.
- inspect player: View your stats, states, and abilities.
- help: Show this help message.
        """)
    # Explain how to find valid commands when an unknown command is entered.
    else:
        print("Please use a valid command. You can get an overview of the commands by typing 'help'.")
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
# -