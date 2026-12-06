# Defines the reusable properties for each kind of item in the game.
# Each item name maps to its effects, stats, condition, enchantments, and tags.
item_templates =    {
                        "chainsaw": {
                                    "use_effect": "You start the chainsaw.",
                                    "stats": {"damage": 25, "durability": 80},
                                    "state": "working",
                                    "enchantments": [],
                                    "tags": []
                                    },
                        "club":     {
                                    "use_effect": "You swing the club.",
                                    "stats": {"damage": 8, "durability": 50},
                                    "state": "worn",
                                    "enchantments": [],
                                    "tags": []
                                    },
                        "map":      {
                                    "use_effect": "You unfold the map.",
                                    "stats": {},
                                    "state": "usable",
                                    "enchantments": [],
                                    "tags": []
                                    }
                    }