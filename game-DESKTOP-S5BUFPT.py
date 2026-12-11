#generate a game state object that will hold all the game data and state information.
from copy import deepcopy

from data.player import player_template
from data.rooms import room_definitions
from systems.room_system import build_rooms

STARTING_ROOM = "Hall"

class Game:
    def __init__(self):
        self.inventory = []
        self.player = deepcopy(player_template)
        self.currentroom = "Hall"
        self.next_entity_id = 1
        self.rooms = build_rooms(room_definitions, self)

        if STARTING_ROOM not in self.rooms:
            raise ValueError(
                f"Starting room '{STARTING_ROOM}' "
                "does not exist in the room definitions."
            )

        self.currentroom = STARTING_ROOM
    def generate_id(self):
        """Generate a unique ID for a game entity."""
        entity_id = self.next_entity_id
        self.next_entity_id += 1
        return entity_id