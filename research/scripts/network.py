"""Carte des connexions d'IE3 (`JinmyakuData.dat`) : joueurs à recruter, coûts et liens (#50, C85).

    research/.venv/bin/python research/scripts/network.py           # tableau des cases
    research/.venv/bin/python research/scripts/network.py chapters  # joueurs recrutables sans condition, par chapitre

Même idée qu'IE2 (C88 d'IE2), fiches un peu différentes : u16 nombre de cases, puis par case u8 page, u8 consigne
(8 = aucune, 100 + chapitre × 10 = chapitre fini), u16 niveau du joueur, u16 coût en points d'amitié, u16 x, u16 y,
u16 joueur, u16 sorte, u16, u16 ; une case sans joueur est un trésor (sorte 2, 4 octets de plus) ou un jalon (sorte 3 :
u16 0 = joueur / 2 = chapitre, u16 n°, u16 longueur, titre). Ensuite u16 nombre de liens et des paires u8.
"""
from __future__ import annotations

import heapq
import struct
import sys
from typing import NamedTuple

NODE = struct.Struct("<BBHHHHHHHH")
NO_OBJECTIVE = 8
TREASURE, MILESTONE = 2, 3


class Node(NamedTuple):
    objective: int
    level: int
    cost: int
    player: int
    kind: int
    title: str = ""


def read_network(data: bytes) -> tuple[list[Node], list[tuple[int, int]]]:
    nodes = []
    pos = 2
    for _ in range(struct.unpack_from("<H", data)[0]):
        _, objective, level, cost, _, _, player, kind, _, _ = NODE.unpack_from(data, pos)
        pos += NODE.size
        title = ""
        if not player and kind == TREASURE:
            pos += 4
        elif not player:
            length = struct.unpack_from("<H", data, pos + 4)[0]
            title = data[pos + 6:pos + 6 + length].rstrip(b"\0").decode("latin1")
            pos += 6 + length
        nodes.append(Node(objective, level, cost, player, kind, title))
    count = struct.unpack_from("<H", data, pos)[0]
    return nodes, [(data[pos + 2 + 2 * k], data[pos + 3 + 2 * k]) for k in range(count)]


def open_players(nodes: list[Node], links: list[tuple[int, int]], chapter: int, start: tuple[int, ...]) -> list[int]:
    """Coûts, dans l'ordre le moins cher, des joueurs qu'on peut atteindre pendant ce chapitre depuis les cases `start`,
    sans passer par une case qui demande un niveau d'équipe, des joueurs ou un jalon « recrue »."""
    near: dict[int, list[int]] = {}
    for a, b in links:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    seen = set(start)
    waiting: list[tuple[int, int]] = []

    def spread(index: int) -> None:
        for other in near.get(index, ()):
            node = nodes[other]
            chapter_done = node.objective >= 120 and node.objective // 10 - 10 < chapter
            if other in seen or not (node.objective == NO_OBJECTIVE or chapter_done):
                continue
            seen.add(other)
            if node.player:
                heapq.heappush(waiting, (node.cost, other))
            else:
                spread(other)

    for index in start:
        spread(index)
    costs = []
    while waiting:
        cost, index = heapq.heappop(waiting)
        costs.append(cost)
        spread(index)
    return costs


def main(argv: list[str]) -> None:
    from rom3ds import Game
    with Game() as game:
        nodes, links = read_network(game.get("logic/JinmyakuData.dat", "en"))
        numbers = struct.unpack("<2582H", game.get("logic/unitno.dat", "en"))
        base = game.get("logic/unitbase.dat", "en")
    if argv == ["chapters"]:
        for chapter in range(3, 12):  # cases 0 et 1 : Mark et Direm
            costs = open_players(nodes, links, chapter, (0, 1))
            print(f"ch. {chapter} : {len(costs)} joueurs ; coût des 10 premiers : {sum(costs[:10])}")
        return
    for index, node in enumerate(nodes):
        record = numbers.index(node.player) if node.player else 0
        name = base[104 * record:104 * record + 28].split(b"\0")[0].decode("latin1") if node.player else node.title
        near = sorted({a + b - index for a, b in links if index in (a, b)})
        print(index, name, node.player or "", record or "", f"niveau {node.level}, {node.cost} points",
              f"consigne {node.objective}", near)


if __name__ == "__main__":
    main(sys.argv[1:])
