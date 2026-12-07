# Displays the player's current location, stats, conditions, and abilities.
def inspect_player(player, currentroom):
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