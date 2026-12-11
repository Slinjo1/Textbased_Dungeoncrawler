from game import Game

from systems.inventory_system import format_inventory
from systems.command_system import process_command


game = Game()

print("Welcome to the Dungeon Crawler Game!")

if input("Do you want to play (y/n)? ").lower() == "n":
    exit()


while True:
    print(f"""
------------------------------
inventory: {format_inventory(game.inventory)}
You are in the {game.currentroom}.
Health: {game.player["stats"]["health"]}/{game.player["stats"]["max_health"]}
Level: {game.player["stats"]["level"]}
    """)

    command = input(">")

    process_command(command, game)