"""triggers.py sans ROM : découpage d'un script de chapitre et cibles d'une étape."""
import unittest
from types import SimpleNamespace

from triggers import SPAWN, TALK, functions, targets


def instruction(number: int, opcode: int, *args: int) -> SimpleNamespace:
    return SimpleNamespace(number=number, opcode=opcode, args=args)


CODE = [
    # apparitions : carte, étape 10300, personnage 3001 à (10.5, 0.2, -9.5)
    instruction(1, 0x3001, 61, SPAWN),
    instruction(2, 0x7011, 0, 53),
    instruction(3, 0x7003, 10300, 65541),
    instruction(4, 0x305A, 3001, 1, 43008, 860, -38912),
    # conversation : même carte et même étape, personnages 3001 et 3606
    instruction(5, 0x3001, 62, TALK),
    instruction(6, 0x7011, 0, 54),
    instruction(7, 0x7003, 65541, 10300),
    instruction(8, 0x7003, 0, 3001),
    instruction(9, 0x7003, 0, 3606),
    instruction(10, 0x2010, 32010300),
    # étape entre 10500 et 10900
    instruction(11, 0x3001, 76, TALK),
    instruction(12, 0x7011, 0, 68),
    instruction(13, 0x7006, 10500, 65541),
    instruction(14, 0x7005, 65541, 10900),
    instruction(15, 0x2018, 32019110),
    # objet au sol posé par la 2e commande d'apparition (tour Condor, étape 101100)
    instruction(16, 0x3001, 117, SPAWN),
    instruction(17, 0x7011, 0, 133),
    instruction(18, 0x7003, 101100, 65541),
    instruction(19, 0x308C, 2003, 1, 22528, 655, 0),
    instruction(20, 0x3001, 118, TALK),
    instruction(21, 0x7011, 0, 134),
    instruction(22, 0x7003, 101100, 65541),
    instruction(23, 0x7003, 0, 2003),
    instruction(24, 0x2018, 32101100),
]
TEXTS = {2: [(0, b"mr02b08")], 6: [(0, b"mr02b08")], 12: [(0, b"mr07b03")],
         17: [(0, b"mr32b14")], 21: [(0, b"mr32b14")]}


class TestTriggers(unittest.TestCase):
    def test_talk_targets_take_their_position_from_the_spawn(self) -> None:
        found = targets(functions(CODE, TEXTS), 10300)
        self.assertEqual([3001, 3606], [target.person for target in found])
        self.assertEqual((10.5, 0.21, -9.5), found[0].position)
        self.assertIsNone(found[1].position)
        self.assertEqual([32010300], found[0].events)

    def test_second_spawn_command(self) -> None:
        found = targets(functions(CODE, TEXTS), 101100)
        self.assertEqual([(2003, (5.5, 0.16, 0.0))], [(target.person, target.position) for target in found])

    def test_step_bounds(self) -> None:
        found = functions(CODE, TEXTS)
        self.assertEqual([32019110], targets(found, 10700)[0].events)
        self.assertEqual([], targets(found, 11000))


if __name__ == "__main__":
    unittest.main()
