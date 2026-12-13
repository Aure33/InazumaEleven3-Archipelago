"""play.py sans ROM ni émulateur : chemin sur la grille et axes du Circle Pad."""
import unittest

from play import pad_toward, path


class TestPlay(unittest.TestCase):
    def test_path_goes_around_closed_passages(self) -> None:
        self.assertEqual([(0, 0), (1, 0), (2, 0)], path((0, 0), (2, 0), set(), 0.5))
        closed = {((0, 0), (1, 0)), ((0, 0), (1, 1)), ((0, 0), (1, -1))}
        route = path((0, 0), (2, 0), closed, 0.5)
        self.assertEqual((2, 0), route[-1])
        self.assertNotIn((route[0], route[1]), closed)

    def test_pad_follows_the_camera(self) -> None:
        straight = {"right": (1.0, 0.0), "forward": (0.0, -1.0)}
        self.assertEqual((127, 0), pad_toward(straight, 3, 0))
        self.assertEqual((0, 127), pad_toward(straight, 0, -3))
        turned = {"right": (0.0, 1.0), "forward": (1.0, 0.0)}
        self.assertEqual((127, 0), pad_toward(turned, 0, 3))


if __name__ == "__main__":
    unittest.main()
