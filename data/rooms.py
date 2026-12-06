room_definitions = {
           "Hall"   :   {
                        "directions": {"south": "Kitchen", "north": "Dining Room", "east": "Dining Room"},
                        "items" : [
                            "chainsaw",
                            "club",
                            "map",
                            "chainsaw"
                        ],
                        "description": "A dusty hall with doors leading in two directions."
                        },
           "Kitchen":   {
                        "directions": {"north": "Hall"},
                        "items" : [],
                        "description": "An old kitchen with a cold fireplace."
                        },
           "Dining Room":   {
                        "directions": {"south": "Hall"},
                        "items" : [],
                        "description": "A quiet dining room with a long wooden table."
                        },
        }