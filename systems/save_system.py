
import json
from pathlib import Path


DEFAULT_SAVE_PATH = Path("saves/savegame.json")
SAVE_VERSION = 1


def save_game(game, filepath=DEFAULT_SAVE_PATH):
    """Save the current game state to a JSON file."""

    save_data = {
        "version": SAVE_VERSION,
        "player": game.player,
        "inventory": game.inventory,
        "currentroom": game.currentroom,
        "next_entity_id": game.next_entity_id,
        "rooms": game.rooms
    }

    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    filepath.write_text(
        json.dumps(save_data, indent=4),
        encoding="utf-8"
    )

    return filepath


def validate_save_data(data):
    """Check whether loaded save data has the required structure."""

    if not isinstance(data, dict):
        raise ValueError("Save data must be a dictionary.")

    if data.get("version") != SAVE_VERSION:
        raise ValueError("Unsupported save file version.")

    required_fields = (
        "player",
        "inventory",
        "currentroom",
        "next_entity_id",
        "rooms"
    )

    for field in required_fields:
        if field not in data:
            raise ValueError(
                f"Save file is missing '{field}'."
            )

    if not isinstance(data["player"], dict):
        raise ValueError("Invalid player data.")

    if not isinstance(data["player"].get("stats"), dict):
        raise ValueError("Invalid player stats.")

    if not isinstance(data["inventory"], list):
        raise ValueError("Invalid inventory.")

    if not isinstance(data["rooms"], dict) or not data["rooms"]:
        raise ValueError("Invalid room data.")

    if data["currentroom"] not in data["rooms"]:
        raise ValueError("Current room does not exist in the save.")

    next_id = data["next_entity_id"]

    if (
        not isinstance(next_id, int)
        or isinstance(next_id, bool)
        or next_id < 1
    ):
        raise ValueError("Invalid next entity ID.")

    all_ids = []

    def validate_item(item):
        required_item_fields = (
            "id",
            "name",
            "use_effect",
            "stats",
            "state",
            "enchantments",
            "tags"
        )

        if not isinstance(item, dict):
            raise ValueError("Invalid item data.")

        for field in required_item_fields:
            if field not in item:
                raise ValueError(
                    f"Item is missing '{field}'."
                )

        item_id = item["id"]

        if (
            not isinstance(item_id, int)
            or isinstance(item_id, bool)
            or item_id < 1
        ):
            raise ValueError("Invalid item ID.")

        if not isinstance(item["name"], str):
            raise ValueError("Invalid item name.")

        if not isinstance(item["stats"], dict):
            raise ValueError("Invalid item stats.")

        if not isinstance(item["enchantments"], list):
            raise ValueError("Invalid item enchantments.")

        if not isinstance(item["tags"], list):
            raise ValueError("Invalid item tags.")

        all_ids.append(item_id)

    for item in data["inventory"]:
        validate_item(item)

    for room_name, room in data["rooms"].items():

        if not isinstance(room, dict):
            raise ValueError(
                f"Invalid room data for '{room_name}'."
            )

        for field in ("description", "directions", "items"):
            if field not in room:
                raise ValueError(
                    f"Room '{room_name}' is missing '{field}'."
                )

        if not isinstance(room["description"], str):
            raise ValueError("Invalid room description.")

        if not isinstance(room["directions"], dict):
            raise ValueError("Invalid room directions.")

        if not isinstance(room["items"], list):
            raise ValueError("Invalid room items.")

        for destination in room["directions"].values():
            if destination not in data["rooms"]:
                raise ValueError(
                    f"Room '{room_name}' points to an unknown room."
                )

        for item in room["items"]:
            validate_item(item)

    if len(all_ids) != len(set(all_ids)):
        raise ValueError("Duplicate entity IDs in save file.")

    if all_ids and next_id <= max(all_ids):
        raise ValueError("Next entity ID is not valid.")


def load_game(game, filepath=DEFAULT_SAVE_PATH):
    """Load a save file into the existing Game object."""

    filepath = Path(filepath)

    try:
        data = json.loads(
            filepath.read_text(encoding="utf-8")
        )
    except json.JSONDecodeError as error:
        raise ValueError("Save file contains invalid JSON.") from error

    validate_save_data(data)

    # Only update the game after the complete save has been validated.
    game.player = data["player"]
    game.inventory = data["inventory"]
    game.currentroom = data["currentroom"]
    game.next_entity_id = data["next_entity_id"]
    game.rooms = data["rooms"]

    return True
