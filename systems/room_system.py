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
