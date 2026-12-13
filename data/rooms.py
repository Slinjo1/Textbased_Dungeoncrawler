room_definitions = {
    "Hall": {
        "directions": {
            "south": "Kitchen",
            "north": "Dining Room",
            "east": "Dining Room",
        },
        "items": [
            "chainsaw",
            "club",
            "map",
            "chainsaw",
        ],
        "objects": [
            {"template": "wooden_chest"},
        ],
        "description": "A dusty hall with doors leading in two directions.",
    },

    "Kitchen": {
        "directions": {"north": "Hall"},
        "items": [],
        "objects": [],
        "description": "An old kitchen with a cold fireplace.",
    },

    "Dining Room": {
        "directions": {"south": "Hall"},
        "items": [],
        "objects": [],
        "description": "A quiet dining room with a long wooden table.",
    },
}