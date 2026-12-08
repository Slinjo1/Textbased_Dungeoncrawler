from data.items import item_templates

from systems.inventory_system import get
from systems.item_system import inspect_item, use
from systems.player_system import inspect_player
from systems.room_system import go, inspect_room

# Processes player commands and delegates them to the appropriate systems.
def process_command(command, rooms, currentroom, inventory, player):

    # Split the command into its verb and any remaining arguments.
    move = command.strip().split(" ", 1)

    # Pick up an item, requiring a name after the get command.
    if move[0].lower() == "get":
        if len(move) > 1 and move[1].strip():
            get(move[1].strip(), rooms, currentroom, inventory)
        else:
            print("Please specify an item to get.")

    # Travel through an exit, requiring a direction after the go command.
    elif move[0].lower() == "go":
        if len(move) > 1 and move[1].strip():
            currentroom = go(move[1].strip(), rooms, currentroom)
        else:
            print("Please specify a direction to go.")

    # Use an owned item; a copy number is needed when several copies match.
    elif move[0].lower() == "use":
        if len(move) > 1 and move[1].strip():
            use(move[1].strip(), inventory)
        else:
            print("Please specify an item to use.")

    # Inspect the room, player, or an item from the inventory.
    elif move[0].lower() == "inspect":

        # Require a target after the inspect command.
        if len(move) < 2 or not move[1].strip():
            print("Use 'inspect <item>', 'inspect room', or 'inspect player'.")

        # Route reserved targets to their dedicated inspection functions.
        elif move[1].strip().lower() == "room":
            inspect_room(rooms, currentroom)

        elif move[1].strip().lower() in ("player", "stats"):
            inspect_player(player, currentroom)

        # Only template names are dispatched to the item inspection function.
        else:
            item_spec = move[1].strip()
            item_name = item_spec.rsplit(" ", 1)[0].strip().lower()

            if item_spec.lower() in item_templates:
                inspect_item(item_spec, inventory)

            elif item_name in item_templates:
                inspect_item(item_spec, inventory)

            else:
                print(
                    f"{item_spec} is not a valid item, room, or player. "
                    "Use 'inspect <item>', 'inspect room', or "
                    "'inspect player'."
                )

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
        print(
            "Please use a valid command. You can get an overview "
            "of the commands by typing 'help'."
        )

    # Return the current room because movement might have changed it.
    return currentroom