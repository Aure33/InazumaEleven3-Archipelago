import struct
from unittest import TestCase

from .. import ram
from ..chest_text import WORDS, chest_in_reach, message, player_position, pointer_bytes
from ..location_data import CHEST_POSITIONS, CHESTS
from ..releases import TEAM_OGRE_ATTACKS

PLACES = TEAM_OGRE_ATTACKS.places


class TestChestText(TestCase):
    def test_every_chest_has_a_place(self) -> None:
        self.assertEqual({data.number for data in CHESTS}, set(CHEST_POSITIONS))

    def test_nearest_closed_chest(self) -> None:
        room, x, z = PLACES[1]
        chests = {data.number for data in CHESTS}
        self.assertEqual(1, chest_in_reach(room, (x + 0.5, z), bytes(128), 1, chests, PLACES))
        self.assertNotEqual(1, chest_in_reach(room, (x + 0.5, z), b"\x02" + bytes(127), 1, chests, PLACES))  # opened
        self.assertIsNone(chest_in_reach("mr99i03", (x, z), bytes(128), 10, chests, PLACES))
        self.assertIsNone(chest_in_reach(room, (x + 500, z), bytes(128), 1, chests, PLACES))
        self.assertIsNone(chest_in_reach(room, (x, z), bytes(128), 1, set(), PLACES))

    def test_position_under_the_camera(self) -> None:
        # Eye 10 above the aimed point and 10 behind it, looking down at 45 degrees.
        view = struct.pack("<12f", *[0.0] * 8, 0.0, 0.5, 0.5, 0.0)
        self.assertEqual((3.0, 4.0), player_position(struct.pack("<3f", 3, 11.18, 14), view))
        self.assertIsNone(player_position(struct.pack("<3f", 3, 11.18, 14), bytes(48)))
        self.assertIsNone(player_position(struct.pack("<3f", float("nan"), 0, 0), view))

    def test_message(self) -> None:
        self.assertEqual(b"You got:\nSword\nfor Friend!\0", message(WORDS[0], "Sword", "Friend"))
        self.assertEqual(b"Vous obtenez :\nEpee 100!\0", message(WORDS[1], "Épée 100%", None))
        self.assertEqual(b"Erhalten:\nSword\nfur Friend!\0", message(WORDS[2], "Sword", "Friend"))
        smallest = min(text.buffer_size for text in ram.CHEST_TEXTS)
        for words in WORDS:
            for player in (None, "P" * 40):
                text = message(words, "Very long name " * 9, player)
                self.assertLessEqual(len(text), smallest)
                self.assertLessEqual(text.count(b"\n"), 2)

    def test_pointers(self) -> None:
        for text in ram.CHEST_TEXTS:
            self.assertEqual(text.originals, struct.unpack("<6I", pointer_bytes(text, False)))
            self.assertEqual({text.buffer_pointer}, set(struct.unpack("<6I", pointer_bytes(text, True))))
