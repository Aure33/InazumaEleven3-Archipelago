"""Vérifie que les coffres et les passages de chaque carte sont reliés à pied, à chaque étape de l'histoire (C95, C96).

Compare les murs de la ROM (`collision.py`) avec les coffres, les sorties, les passages vers la carte générale (une sortie
ne se traverse pas) et les passants fixes. Les passants d'une carte sont placés par `eve(35020000 + n° de mapidx.dat)`.

    research/.venv/bin/python research/scripts/passages.py [part/parts] [cartes…]    # ex. 1/4 à 4/4 en parallèle
"""
from __future__ import annotations

import re
import struct
import sys
from dataclasses import dataclass, field

import ssd
from collision import PERSON_RADIUS, Ground, read_map, triangles

STORY_STEP = 65541
PEOPLE_SCRIPTS = 35_020_000
OP_IF, OP_BLOCK, OP_PLACE, OP_STROLL = 0x6008, 0x6001, 0x305A, 0x307A
OP_OR, OP_AND = 0x700E, 0x700F
COMPARE = {0x7003: int.__eq__, 0x7004: int.__ne__, 0x7005: int.__lt__, 0x7006: int.__le__}
DOOR = 1.0
"""Demi-taille d’une porte, posée dans un mur."""
NEAR, NEAR_DOOR = 0.4, 0.9
"""Distance d’où l’on touche une sortie, une porte."""


@dataclass
class Person:
    number: int
    x: float
    y: float
    z: float
    conditions: list[int] = field(default_factory=list)


class People:
    """Les passants fixes d'une carte, et les étapes où ils sont là."""

    def __init__(self, code: list[ssd.Instruction]) -> None:
        self.by_number = {ins.number: ins for ins in code}
        self.fixed: list[Person] = []
        strolling: set[int] = set()
        blocks: list[tuple[int, int | None]] = []
        condition = None
        for ins in code:
            while blocks and ins.number >= blocks[-1][0]:
                blocks.pop()
            if ins.opcode == OP_IF:
                condition = ins.args[0]
            elif ins.opcode == OP_BLOCK:
                blocks.append((ins.args[1], condition))
                condition = None
            elif ins.opcode == OP_PLACE:
                x, y, z = (value / 4096 for value in ins.args[2:5])
                self.fixed.append(Person(ins.args[0], x, y, z, [c for _, c in blocks if c is not None]))
            elif ins.opcode == OP_STROLL:
                strolling.add(ins.args[0])
        self.fixed = [person for person in self.fixed if person.number not in strolling]

    def holds(self, number: int, step: int) -> bool:
        """La condition est vraie à cette étape ; une condition sur autre chose que l'étape est tenue pour vraie."""
        ins = self.by_number.get(number)
        if ins is None:
            return True
        if ins.opcode == OP_OR:
            return any(self.holds(part, step) for part in ins.args)
        if ins.opcode == OP_AND:
            return all(self.holds(part, step) for part in ins.args)
        if ins.opcode in COMPARE and STORY_STEP in ins.args:
            return bool(COMPARE[ins.opcode](*(step if value == STORY_STEP else value for value in ins.args)))
        return True

    def at(self, step: int) -> list[Person]:
        return [person for person in self.fixed if all(self.holds(c, step) for c in person.conditions)]

    def steps(self) -> list[int]:
        """Une étape de chaque côté de chaque borne."""
        bounds = {value for ins in self.by_number.values() if ins.opcode in COMPARE and STORY_STEP in ins.args
                  for value in ins.args if value != STORY_STEP}
        return sorted({0, *bounds, *(value + 1 for value in bounds)})


def map_numbers(data: bytes) -> dict[str, int]:
    """mapidx.dat : code de carte → numéro."""
    return {found[1].decode(): struct.unpack("<H", found[2])[0]
            for found in re.finditer(rb"(mr\d\d[a-z]\d\d)\0(..)", data, re.DOTALL)}


def main(argv: list[str]) -> None:
    import extract_rom_data as data
    import walk
    from rom3ds import Game
    part, parts = map(int, argv.pop(0).split("/")) if argv and "/" in argv[0] else (1, 1)
    with Game() as game:
        rom = data.Rom(game)
        numbers = map_numbers(game.get("logic/mapidx.dat"))
        for code in argv or sorted(set(numbers) & set(rom.map_scripts))[part - 1::parts]:
            exits, box = [], None  # (nom, x, y, z, demi-tailles x et z, distance d'où on le touche)
            for ins in rom.map_scripts[code][0]:
                found = (raw.decode("latin-1") for _, raw in rom.map_scripts[code][1].get(ins.number, []))
                target = next((name for name in found if data.MAP_CODE.fullmatch(name)), None)
                if ins.opcode == data.OP_BOX:
                    box = [value / 4096 for value in ins.args]
                elif ins.opcode == data.OP_EXIT and target:
                    x, y, z, half_x, _, half_z = (value / 4096 for value in ins.args[:6])
                    exits.append((target, x, y, z, half_x, half_z, NEAR))
                elif ins.opcode == data.OP_LINK and box and target and len(ins.args) == data.DOOR_ARGS:
                    exits.append((target, *box[1:4], DOOR, DOOR, NEAR_DOOR))
                elif ins.opcode == data.OP_LINK and box and ins.args[0] == 10:
                    exits.append(("carte générale", *box[1:5], box[6], NEAR))
            boxes = walk.chest_boxes(rom.map_scripts[code][0])
            objects = data.read_map_objects(rom.crc_pack("mrobj", "{}obj.dat").get(code, bytes(16)))
            chests = {number: boxes[local] for local, number in objects.items() if local in boxes}
            try:
                ground = Ground(triangles(read_map(game, code)), step=0.125)
            except KeyError:
                continue
            points = {f"{name} ({x:.0f}, {z:.0f})": ground.inside(x, z, half_x + near, half_z + near)
                      for name, x, _, z, half_x, half_z, near in exits}
            points |= {f"coffre {n}": ground.around(x, z, 1.5) for n, (x, z) in chests.items()}
            for _, x, y, z, half_x, half_z, _ in exits:
                ground.closed |= {node for node in ground.inside(x, z, half_x, half_z) if abs(node[2] - y) < 2}
            free = ground.areas(points)
            if len(free) > 1:
                print(code, "toujours :", " | ".join(", ".join(sorted(group)) for group in sorted(free, key=len)), flush=True)
            script = rom.eve.get(PEOPLE_SCRIPTS + numbers.get(code, -1))
            people = People(ssd.parse(script)[0]) if script else None
            before = free
            for step in people.steps() if people and people.fixed else ():
                shut = {node for who in people.at(step) for node in ground.around(who.x, who.z, PERSON_RADIUS)
                        if abs(node[2] - who.y) < 1.5}
                now = ground.areas(points, shut)
                if now != before:
                    print(code, f"dès {step} :", "comme sans passant" if now == free else
                          " | ".join(", ".join(sorted(group)) for group in sorted(now, key=len)), flush=True)
                before = now


if __name__ == "__main__":
    main(sys.argv[1:])
