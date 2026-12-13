
from data.items import item_templates

from systems.interaction_system import inspect_object, open_object
from systems.inventory_system import get, drop 
from systems.item_system import inspect_item, use
from systems.player_system import inspect_player
from systems.room_system import go, inspect_room
from systems.save_system import save_game, load_game


def process_command(command, game):
    move = command.strip().split(" ", 1)

    if move[0].lower() == "get":
        if len(move) > 1 and move[1].strip():
            get(
                move[1].strip(),
                game.rooms,
                game.currentroom,
                game.inventory
            )
        else:
            print("Please specify an item to get.")

    elif move[0].lower() == "drop":
        if len(move) > 1 and move[1].strip():
            drop(
                move[1].strip(),
                game.rooms,
                game.currentroom,
                game.inventory
            )
        else:
            print("Please specify an item to drop.")

    elif move[0].lower() == "go":
        if len(move) > 1 and move[1].strip():
            game.currentroom = go(
                move[1].strip(),
                game.rooms,
                game.currentroom
            )
        else:
            print("Please specify a direction to go.")

    elif move[0].lower() == "use":
        if len(move) > 1 and move[1].strip():
            use(move[1].strip(), game.inventory)
        else:
            print("Please specify an item to use.")

    elif move[0].lower() == "open":
        if len(move) > 1 and move[1].strip():
            room = game.rooms[game.currentroom]
            open_object(move[1].strip(), room)
        else:
            print("Please specify an object to open.")

    elif move[0].lower() == "inspect":
        if len(move) < 2 or not move[1].strip():
            print("Use 'inspect <item>', 'inspect room', or 'inspect player'.")

        elif move[1].strip().lower() == "room":
            inspect_room(game.rooms, game.currentroom)

        elif move[1].strip().lower() in ("player", "stats"):
            inspect_player(game.player, game.currentroom)

        else:
            item_spec = move[1].strip()
            item_name = item_spec.rsplit(" ", 1)[0].strip().lower()
            room = game.rooms[game.currentroom]
            object_names = [obj["name"].lower() for obj in room["objects"]]

            if item_spec.lower() in object_names:
                inspect_object(item_spec, room)
                
            elif item_spec.lower() in item_templates:
                inspect_item(item_spec, game.inventory)

            elif item_name in item_templates:
                inspect_item(item_spec, game.inventory)

            else:
                print(
                    f"{item_spec} is not a valid item, room, or player. "
                    "Use 'inspect <item>', 'inspect room', or "
                    "'inspect player'."
                )

                
    elif move[0].lower() == "save":
        try:
            filepath = save_game(game)
            print(f"Game saved to '{filepath}'.")
        except OSError as error:
            print(f"Could not save the game: {error}")

    elif move[0].lower() == "load":
        try:
            load_game(game)
            print("Game loaded successfully.")
        except (OSError, ValueError) as error:
            print(f"Could not load the game: {error}")


    elif move[0].lower() == "help":
        print("""
Available commands:
- get <item>: Pick up an item.
- go <direction>: Move in a specific direction.
- use <item> [number]: Use an item from your inventory.
- inspect <item> [number]: View an item's details.
- inspect room: Look around the current room.
- inspect player: View your stats, states, and abilities.
- drop <item> [number]: Drop an item in the current room.
- open <object>: Open an object in the current room.
- help: Show this help message.
        """)

    else:
        print(
            "Please use a valid command. You can get an overview "
            "of the commands by typing 'help'."
        )
