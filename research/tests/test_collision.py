"""Tests de collision.py et passages.py, sur une carte fabriquée (pas de ROM)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from collision import Ground, triangles
from passages import People, map_numbers
from ssd import Instruction


def quad(*corners: tuple[int, int, int]) -> list[tuple[tuple[int, int, int], ...]]:
    return [(corners[0], corners[1], corners[2]), (corners[0], corners[2], corners[3])]


def bcd(faces: list[tuple[tuple[int, int, int], ...]], scale: int = 4096) -> bytes:
    """Un fichier de collisions d'un seul bloc."""
    points = b"".join(struct.pack("<3h", *point) for face in faces for point in face)
    points += bytes(-len(points) % 4)
    corners = b"".join(struct.pack("<8H", 3 * n, 3 * n + 1, 3 * n + 2, 0, 0, 0, 0, 0) for n in range(len(faces)))
    block = bytes(0x28) + struct.pack("<4I", 3 * len(faces), len(faces), 0x38, 0x38 + len(points)) + points + corners
    return b"BCD\0" + struct.pack("<7I", 0, 0x20, 1, 0, 0, 0, scale) + block


FLOOR = quad((-5, 0, -5), (5, 0, -5), (5, 0, 5), (-5, 0, 5))


def wall(start: int, end: int) -> list[tuple[tuple[int, int, int], ...]]:
    """Mur x = 0, de z = start à z = end."""
    return quad((0, 0, start), (0, 3, start), (0, 3, end), (0, 0, end))


def test_triangles_apply_the_scale() -> None:
    faces = triangles(bcd(FLOOR, 8192))
    assert faces.shape == (2, 3, 3)
    assert faces.min() == -10 and faces.max() == 10


def test_areas_and_path_follow_the_walls() -> None:
    whole, split = Ground(triangles(bcd(FLOOR + wall(-5, 3)))), Ground(triangles(bcd(FLOOR + wall(-5, 5))))
    for ground, groups in ((whole, {frozenset({"left", "right"})}), (split, {frozenset({"left"}), frozenset({"right"})})):
        points = {"left": ground.around(-3, 0, 0.5), "right": ground.around(3, 0, 0.5)}
        assert ground.areas(points) == groups
    route = whole.path((-12, 0, 0.0), [(12, 0, 0.0)])
    assert max(node[1] for node in route) * whole.step > 3  # contourne le mur
    assert split.path((-12, 0, 0.0), [(12, 0, 0.0)]) == []


def test_a_person_closes_the_gap() -> None:
    ground = Ground(triangles(bcd(FLOOR + wall(-5, 4))))
    points = {"left": ground.around(-3, 0, 0.5), "right": ground.around(3, 0, 0.5)}
    assert len(ground.areas(points)) == 1
    assert len(ground.areas(points, ground.around(0, 4.5, 0.69))) == 2


def test_people_and_their_steps() -> None:
    code = [Instruction(1, 0x6008, (0,), (2,)), Instruction(2, 0x700E, (0, 0), (3, 4)),
            Instruction(3, 0x7005, (0, 0), (65541, 10400)), Instruction(4, 0x700F, (0, 0), (5, 6)),
            Instruction(5, 0x7005, (0, 0), (10500, 65541)), Instruction(6, 0x7005, (0, 0), (65541, 11700)),
            Instruction(7, 0x6001, (0, 0), (0, 9)), Instruction(8, 0x305A, (), (1540, 7, 4096, 0, -8192)),
            Instruction(9, 0x6002, (), (0, 7)), Instruction(10, 0x305A, (), (1565, 9, 0, 0, 0)),
            Instruction(11, 0x307A, (), (1565, 9, 0, 0, 0, 0))]
    people = People(code)
    assert [(p.number, p.x, p.z) for p in people.fixed] == [(1540, 1.0, -2.0)]  # 1565 se promène
    assert [len(people.at(step)) for step in (10399, 10400, 10500, 10501, 11700)] == [1, 0, 0, 1, 0]
    assert people.steps() == [0, 10400, 10401, 10500, 10501, 11700, 11701]


def test_map_numbers() -> None:
    assert map_numbers(bytes(12) + b"mr01b07\0\x64\0\x2c\0mr07b03\0\xe4\x02\x17\0") == {"mr01b07": 100, "mr07b03": 740}
