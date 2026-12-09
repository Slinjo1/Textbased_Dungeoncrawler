
from systems.item_system import create_item


def build_rooms(room_definitions, game):
    rooms = {}

    for room_name, definition in room_definitions.items():
        room = {
            "directions": definition["directions"].copy(),
            "items": [],
            "description": definition["description"]
        }

        for item_name in definition["items"]:
            item_instance = create_item(item_name, game)
            room["items"].append(item_instance)

        rooms[room_name] = room

    return rooms


def inspect_room(rooms, currentroom):
    room = rooms[currentroom]

    print(f"\n{currentroom}: {room['description']}")

    if room["items"]:
        print(f"Items here: {', '.join(item['name'] for item in room['items'])}")
    else:
        print("There are no items here.")

    print(f"Exits: {', '.join(room['directions'])}")


def go(direction, rooms, currentroom):
    if direction in rooms[currentroom]["directions"]:
        currentroom = rooms[currentroom]["directions"][direction]
        print(f"You are now in the {currentroom}.")
    else:
        print(f"You can't go {direction} from here.")

    return currentroom
