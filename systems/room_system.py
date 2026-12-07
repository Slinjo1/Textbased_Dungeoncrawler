from systems.item_system import create_item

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

# Shows the current room's description, available items, and exits.
def inspect_room(rooms, currentroom):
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