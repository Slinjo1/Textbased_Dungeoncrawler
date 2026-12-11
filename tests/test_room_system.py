
import unittest

from game import Game
from systems.room_system import validate_room_definitions


class TestRoomValidation(unittest.TestCase):

    def setUp(self):
        self.valid_rooms = {
            "Hall": {
                "description": "A large hall.",
                "directions": {
                    "south": "Kitchen"
                },
                "items": ["chainsaw"]
            },
            "Kitchen": {
                "description": "An old kitchen.",
                "directions": {
                    "north": "Hall"
                },
                "items": []
            }
        }

    def test_valid_rooms_are_accepted(self):
        validate_room_definitions(self.valid_rooms)

    def test_empty_definitions_are_rejected(self):
        with self.assertRaises(ValueError):
            validate_room_definitions({})

    def test_missing_description_is_rejected(self):
        invalid_rooms = {
            "Hall": {
                "directions": {},
                "items": []
            }
        }

        with self.assertRaisesRegex(
            ValueError, "missing required field"
        ):
            validate_room_definitions(invalid_rooms)

    def test_unknown_exit_is_rejected(self):
        invalid_rooms = {
            "Hall": {
                "description": "A hall.",
                "directions": {
                    "north": "Attic"
                },
                "items": []
            }
        }

        with self.assertRaisesRegex(
            ValueError, "unknown room"
        ):
            validate_room_definitions(invalid_rooms)

    def test_unknown_item_is_rejected(self):
        invalid_rooms = {
            "Hall": {
                "description": "A hall.",
                "directions": {},
                "items": ["not_an_item"]
            }
        }

        with self.assertRaisesRegex(
            ValueError, "unknown item template"
        ):
            validate_room_definitions(invalid_rooms)


class TestGameCreation(unittest.TestCase):

    def test_game_creates_valid_rooms(self):
        game = Game()

        self.assertIn(game.currentroom, game.rooms)

    def test_item_ids_are_unique(self):
        game = Game()

        all_items = []

        for room in game.rooms.values():
            all_items.extend(room["items"])

        item_ids = [item["id"] for item in all_items]

        self.assertEqual(
            len(item_ids),
            len(set(item_ids))
        )

    def test_id_counter_is_updated(self):
        game = Game()

        all_items = []

        for room in game.rooms.values():
            all_items.extend(room["items"])

        self.assertEqual(
            game.next_entity_id,
            len(all_items) + 1
        )


if __name__ == "__main__":
    unittest.main()
