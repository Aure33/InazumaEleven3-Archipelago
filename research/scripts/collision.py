"""Murs et sols d'une carte, lus dans la ROM (`model/obj/mr_bcd`, fichier « mrXXyYYa.bcd », C96), et trajets à pied.

Fichier : « BCD\\0 », nombre de blocs à +12, échelle à +28 (sommet × échelle / 4096), blocs dès 0x20, alignés sur 16
octets. Bloc : 6 × s32 de bornes, puis à +0x28 nombre de sommets, nombre de faces, leurs positions dans le bloc ;
sommets 3 × s16 ; faces de 16 octets (3 sommets, 3 faces voisines, u32).

    research/.venv/bin/python research/scripts/collision.py mr07b03      # résumé et coffres atteignables
"""
from __future__ import annotations

import heapq
import math
import struct
import sys
import zlib
from collections.abc import Iterable

import numpy as np

Node = tuple[int, int, float]
"""Case (x / pas, z / pas) et hauteur du sol."""

MARK_RADIUS = 0.334
"""Distance entre Mark et un mur qui l'arrête (mesurée en jeu, C96)."""
PERSON_RADIUS = 0.69
"""Distance entre Mark et un passant qui l'arrête (mesurée en jeu, C96)."""
STEP_UP = 0.35
"""Marche la plus haute que Mark monte d'une case à l'autre."""


def triangles(raw: bytes) -> np.ndarray:
    """Toutes les faces, en coordonnées du jeu : tableau (n, 3 sommets, x y z)."""
    if raw[:4] != b"BCD\0":
        raise ValueError("pas un fichier de collisions")
    count, scale = struct.unpack_from("<I", raw, 12)[0], struct.unpack_from("<I", raw, 28)[0] / 4096
    out, start = [], 0x20
    for _ in range(count):
        vertices, faces, vertices_at, faces_at = struct.unpack_from("<4I", raw, start + 0x28)
        points = np.frombuffer(raw, "<i2", vertices * 3, start + vertices_at).reshape(-1, 3) * scale
        corners = np.frombuffer(raw, "<u2", faces * 8, start + faces_at).reshape(-1, 8)[:, :3]
        out.append(points[corners])
        start = (start + faces_at + faces * 16 + 15) & ~15
    return np.concatenate(out)


class Ground:
    """Cases où Mark peut se tenir."""

    def __init__(self, faces: np.ndarray, step: float = 0.25, radius: float = MARK_RADIUS) -> None:
        self.step = step
        normals = np.cross(faces[:, 1] - faces[:, 0], faces[:, 2] - faces[:, 0])
        lengths = np.linalg.norm(normals, axis=1)
        faces, slope = faces[lengths > 0], abs(normals[lengths > 0][:, 1]) / lengths[lengths > 0]
        self.floors, self.walls = faces[slope > 0.5], faces[slope <= 0.5]
        self.nodes: dict[tuple[int, int], list[float]] = {}
        self.closed: set[Node] = set()
        for face in self.floors:
            self._add_floor(*face)
        for face in self.walls:
            self._add_wall(face, radius)

    def _add_floor(self, a: np.ndarray, b: np.ndarray, c: np.ndarray) -> None:
        divisor = (b[2] - c[2]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[2] - c[2])
        if abs(divisor) < 1e-9:
            return
        low = np.ceil(np.min((a, b, c), axis=0)[[0, 2]] / self.step).astype(int)
        high = np.floor(np.max((a, b, c), axis=0)[[0, 2]] / self.step).astype(int)
        for i in range(low[0], high[0] + 1):
            for j in range(low[1], high[1] + 1):
                x, z = i * self.step, j * self.step
                u = ((b[2] - c[2]) * (x - c[0]) + (c[0] - b[0]) * (z - c[2])) / divisor
                v = ((c[2] - a[2]) * (x - c[0]) + (a[0] - c[0]) * (z - c[2])) / divisor
                if min(u, v, 1 - u - v) < -1e-6:
                    continue
                height = float(u * a[1] + v * b[1] + (1 - u - v) * c[1])
                heights = self.nodes.setdefault((i, j), [])
                if all(abs(height - other) > 0.05 for other in heights):
                    heights.append(height)

    def _add_wall(self, face: np.ndarray, radius: float) -> None:
        flat = face[:, [0, 2]]
        first, second = max(((0, 1), (1, 2), (0, 2)), key=lambda e: np.linalg.norm(flat[e[0]] - flat[e[1]]))
        a, along = flat[first], flat[second] - flat[first]
        length = max(float(along @ along), 1e-9)
        bottom, top = face[:, 1].min(), face[:, 1].max()
        low, high = np.minimum(a, flat[second]) - radius, np.maximum(a, flat[second]) + radius
        for i in range(math.floor(low[0] / self.step), math.ceil(high[0] / self.step) + 1):
            for j in range(math.floor(low[1] / self.step), math.ceil(high[1] / self.step) + 1):
                heights = self.nodes.get((i, j))
                if not heights:
                    continue
                here = np.array((i * self.step, j * self.step))
                nearest = a + along * min(1.0, max(0.0, float((here - a) @ along) / length))
                if np.linalg.norm(nearest - here) < radius:
                    self.closed |= {(i, j, y) for y in heights if top > y + 0.2 and bottom < y + 0.9}

    def around(self, x: float, z: float, radius: float) -> list[Node]:
        """Cases à moins de radius de (x, z), à toutes les hauteurs, libres ou non."""
        reach = int(radius / self.step) + 1
        middle = round(x / self.step), round(z / self.step)
        return [(i, j, y) for i in range(middle[0] - reach, middle[0] + reach + 1)
                for j in range(middle[1] - reach, middle[1] + reach + 1)
                if math.hypot(i * self.step - x, j * self.step - z) <= radius for y in self.nodes.get((i, j), ())]

    def inside(self, x: float, z: float, half_x: float, half_z: float) -> list[Node]:
        """Cases d'une boîte (centre et demi-tailles)."""
        return [(i, j, y) for i in range(math.ceil((x - half_x) / self.step), math.floor((x + half_x) / self.step) + 1)
                for j in range(math.ceil((z - half_z) / self.step), math.floor((z + half_z) / self.step) + 1)
                for y in self.nodes.get((i, j), ())]

    def next_to(self, node: Node, closed: set[Node]) -> Iterable[Node]:
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for y in self.nodes.get((node[0] + i, node[1] + j), ()):
                other = (node[0] + i, node[1] + j, y)
                if abs(y - node[2]) <= STEP_UP and other not in self.closed and other not in closed:
                    yield other

    def areas(self, points: dict[str, list[Node]], closed: Iterable[Node] = ()) -> set[frozenset[str]]:
        """Regroupe les points (nom → cases d'où on les touche) reliés à pied, sans passer par closed."""
        shut, area, sizes = set(closed), {}, []
        touched: dict[str, set[int]] = {}
        for name, starts in points.items():
            for start in starts:
                if start in self.closed or start in shut:
                    continue
                if start not in area:
                    area[start], todo, size = len(sizes), [start], 0
                    while todo:
                        node = todo.pop()
                        size += 1
                        for other in self.next_to(node, shut):
                            if other not in area:
                                area[other] = len(sizes)
                                todo.append(other)
                    sizes.append(size)
                if sizes[area[start]] * self.step ** 2 > 1:  # les miettes entre deux meubles ne comptent pas
                    touched.setdefault(name, set()).add(area[start])
        groups: list[tuple[set[str], set[int]]] = []
        for name in points:
            merged = ({name}, set(touched.get(name, ())))
            for group in [g for g in groups if g[1] & merged[1]]:
                merged[0].update(group[0])
                merged[1].update(group[1])
                groups.remove(group)
            groups.append(merged)
        return {frozenset(names) for names, _ in groups}

    def path(self, start: Node, goals: Iterable[Node], closed: Iterable[Node] = ()) -> list[Node]:
        """Plus court trajet jusqu'à l'un des buts (vide s'il n'y en a pas)."""
        wanted, shut = set(goals), set(closed)
        queue, came, cost = [(0.0, start)], {start: None}, {start: 0.0}
        while queue:
            spent, node = heapq.heappop(queue)
            if node in wanted:
                out = []
                while node is not None:
                    out.append(node)
                    node = came[node]
                return out[::-1]
            if spent > cost[node]:
                continue
            for other in self.next_to(node, shut):
                if spent + self.step < cost.get(other, math.inf):
                    cost[other], came[other] = spent + self.step, node
                    heapq.heappush(queue, (cost[other], other))
        return []


def read_map(game: object, code: str) -> bytes:
    """Le fichier de collisions d'une carte ; KeyError si elle n'en a pas."""
    from extract_rom_data import read_crc_pack
    pack = read_crc_pack(game.get("model/obj/mr_bcd.pkh"), game.get("model/obj/mr_bcd.pkb"))
    return pack[zlib.crc32(f"{code}a.bcd".encode())]


def main(argv: list[str]) -> None:
    import walk
    from rom3ds import Game
    with Game() as game:
        for code in argv:
            ground = Ground(triangles(read_map(game, code)))
            print(f"{code} : {len(ground.floors)} faces de sol, {len(ground.walls)} de mur, {len(ground.nodes)} cases")
            for number, (x, z) in walk.chest_positions(code).items():
                free = any(node not in ground.closed for node in ground.around(x, z, 1.5))
                print(f"  coffre {number} ({x:.1f}, {z:.1f}) : {'approchable' if free else 'HORS D’ATTEINTE'}")


if __name__ == "__main__":
    main(sys.argv[1:])
