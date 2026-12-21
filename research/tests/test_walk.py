"""walk.py sans ROM ni émulateur : boîtes des coffres et point visé par la caméra."""
import unittest
from types import SimpleNamespace

from walk import chest_boxes, ground_point, pad


def instruction(opcode: int, *args: int) -> SimpleNamespace:
    return SimpleNamespace(opcode=opcode, args=args)


class TestWalk(unittest.TestCase):
    def test_box_before_the_chest_link(self) -> None:
        code = [instruction(0x4020, 7, 49152, 0, -65536, 6144, 4096, 10240, 0, 0),
                instruction(0x4021, 4, 1, 0, 1),
                instruction(0x4020, 7, 4096, 0, 8192, 6144, 4096, 10240, 0, 0),
                instruction(0x4021, 16, 470, 0, 3)]
        self.assertEqual({1: (12.0, -16.0)}, chest_boxes(code))

    def test_ground_point_with_a_level_camera(self) -> None:
        self.assertEqual((2.0, 19.0), ground_point((2.0, 17.0, 19.0), (0.0, 0.0, 1.0)))

    def test_ground_point(self) -> None:
        x, z = ground_point((2.0, 17.73, 19.16), (0.0, 0.616, 0.787))
        self.assertAlmostEqual(2.0, x)
        self.assertAlmostEqual(-1.98, z, places=1)

    def test_pad(self) -> None:
        self.assertEqual((127, 0), pad(10, 0))
        self.assertEqual((0, 127), pad(0, -10))  # haut = z décroissant


if __name__ == "__main__":
    unittest.main()
