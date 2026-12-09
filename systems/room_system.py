
from systems.item_system import create_item
from data.items import item_templates

def validate_room_definitions(definitions):
   #Check whether all room definitions are valid.

    if not isinstance(definitions, dict) or not definitions:
        raise ValueError(
            "Room definitions must be a non-empty dictionary."
        )

    valid_room_names = set(definitions.keys())

    for room_name, definition in definitions.items():

        # Check the room name.
        if not isinstance(room_name, str) or not room_name.strip():
            raise ValueError("Every room must have a valid name.")

        # Check that the room definition is a dictionary.
        if not isinstance(definition, dict):
            raise ValueError(
                f"Room '{room_name}' must have a dictionary definition."
            )

        # Check required fields.
        for field in ("description", "directions", "items"):
            if field not in definition:
                raise ValueError(
                    f"Room '{room_name}' is missing required field '{field}'."
                )

        # Check the description.
        description = definition["description"]

        if not isinstance(description, str) or not description.strip():
            raise ValueError(
                f"Room '{room_name}' must have a non-empty description."
            )

        # Check the directions dictionary.
        directions = definition["directions"]

        if not isinstance(directions, dict):
            raise ValueError(
                f"Room '{room_name}' directions must be a dictionary."
            )

        for direction, destination in directions.items():

            if not isinstance(direction, str) or not direction.strip():
                raise ValueError(
                    f"Room '{room_name}' has an invalid direction name."
                )

            if not isinstance(destination, str) or not destination.strip():
                raise ValueError(
                    f"Room '{room_name}' has an invalid destination "
                    f"for direction '{direction}'."
                )

            if destination not in valid_room_names:
                raise ValueError(
                    f"Room '{room_name}' has an exit '{direction}' "
                    f"pointing to unknown room '{destination}'."
                )

        # Check the item list.
        items = definition["items"]

        if not isinstance(items, list):
            raise ValueError(
                f"Room '{room_name}' items must be a list."
            )

        for item_name in items:

            if not isinstance(item_name, str) or not item_name.strip():
                raise ValueError(
                    f"Room '{room_name}' contains an invalid item name."
                )

            if item_name not in item_templates:
                raise ValueError(
                    f"Room '{room_name}' contains unknown item "
                    f"template '{item_name}'."
                )

def build_rooms(room_definitions, game):

    validate_room_definitions(room_definitions)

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
