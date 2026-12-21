"""Marche de Mark en coordonnées du monde, et positions des coffres d'une carte (decisions.md, C41).

La position de Mark n'a pas d'adresse stable (C30), mais la caméra le suit : le point du sol qu'elle vise (œil à FCRAM
0x7B18, matrice de vue à 0xE504) est sa position. Les coffres ont leur position dans le script de la carte : la boîte
(0x4020) qui précède le lien de coffre (0x4021 (4, n°, …)), en virgule fixe (/ 4096).

    python3 research/scripts/walk.py where                  # position de Mark
    python3 research/scripts/walk.py goto <x> <z> [pas]     # marcher en ligne (BizHawk de recherche ouvert)
    research/.venv/bin/python research/scripts/walk.py chests mr07b03   # positions des coffres (lit la ROM)

Vérifié sur la carte mr07b03, où le pad droit = x croissant et le pad haut = z décroissant ; une autre orientation de
caméra demanderait de tourner les axes. Un coffre est un obstacle : se placer à côté, se tourner vers lui, puis A.
"""
from __future__ import annotations

import math
import re
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
EYE, VIEW, SCENE_BUSY = "7B18", "E504", "72DEA18"
GROUND = 1.18
"""Hauteur du sol sous Mark (C30)."""
OP_BOX, OP_LINK, CHEST_LINK = 0x4020, 0x4021, 4
DIRS = {"N": (0, 127), "NE": (90, 90), "E": (127, 0), "SE": (90, -90), "S": (0, -127), "SW": (-90, -90),
        "W": (-127, 0), "NW": (-90, 90)}
"""Directions du Circle Pad (utilisées par minimap.py)."""


def step(direction: str, frames: int) -> str:
    x, y = DIRS[direction]
    return f"analog Circle_Pad_X={x},Circle_Pad_Y={y} {frames}"


def remote(*orders: str) -> list[str]:
    out = subprocess.run([sys.executable, str(HERE / "remote.py"), *orders], capture_output=True, text=True,
                         check=True).stdout
    return out.splitlines()


def read_bytes(lines: list[str], address: str) -> bytes:
    for line in lines:
        match = re.match(rf"read {address} : (.*)", line)
        if match:
            return bytes(int(byte, 16) for byte in match.group(1).split())
    raise ValueError(f"pas de lecture de {address}")


def ground_point(eye: tuple[float, float, float], back: tuple[float, float, float]) -> tuple[float, float]:
    """(x, z) où la caméra touche le sol. `back` = 3e ligne de la matrice de vue (du point visé vers l'œil)."""
    if not back[1]:  # caméra à l'horizontale (certaines scènes) : pas de point au sol
        return eye[0], eye[2]
    distance = (eye[1] - GROUND) / back[1]
    return eye[0] - back[0] * distance, eye[2] - back[2] * distance


def position(lines: list[str]) -> tuple[float, float]:
    eye = struct.unpack("<3f", read_bytes(lines, EYE))
    view = struct.unpack("<12f", read_bytes(lines, VIEW))
    return ground_point(eye, view[8:11])


def where() -> tuple[float, float]:
    return position(remote(f"read {EYE} 12", f"read {VIEW} 48"))


def pad(dx: float, dz: float) -> tuple[int, int]:
    """Position du Circle Pad pour avancer de (dx, dz)."""
    def clamp(value: float) -> int:
        return max(-127, min(127, int(value)))
    return clamp(dx * 40), clamp(-dz * 40)


def goto(x: float, z: float, steps: int = 25, tolerance: float = 1.2) -> tuple[float, float]:
    """Marche vers (x, z) ; contourne un obstacle par le côté. S'arrête si une scène commence."""
    current = where()
    detour, side = 0, 1
    for number in range(steps):
        dx, dz = x - current[0], z - current[1]
        if math.hypot(dx, dz) < tolerance:
            break
        pad_x, pad_y = pad(dx, dz)
        frames = max(8, min(45, int(max(abs(dx), abs(dz)) * 12)))
        if detour:
            pad_x, pad_y = (0, 127 * side) if abs(dx) > abs(dz) else (127 * side, 0)
            frames, detour = 30, detour - 1
        lines = remote(f"analog Circle_Pad_X={pad_x},Circle_Pad_Y={pad_y} {frames}", "wait 8", f"read {EYE} 12",
                       f"read {VIEW} 48", f"read {SCENE_BUSY} 4")
        new = position(lines)
        print(number, (pad_x, pad_y), "->", (round(new[0], 1), round(new[1], 1)), flush=True)
        if read_bytes(lines, SCENE_BUSY)[0]:
            print("scène")
            return new
        if not detour and math.hypot(new[0] - current[0], new[1] - current[1]) < 0.4:
            detour, side = 2, -side
        current = new
    return current


def chest_boxes(code: list) -> dict[int, tuple[float, float]]:
    """N° du coffre dans la carte → (x, z), d'après les instructions du script de la carte."""
    boxes: dict[int, tuple[float, float]] = {}
    box = None
    for instruction in code:
        if instruction.opcode == OP_BOX:
            box = (instruction.args[1] / 4096, instruction.args[3] / 4096)
        elif (instruction.opcode == OP_LINK and len(instruction.args) == 4 and instruction.args[0] == CHEST_LINK
              and box is not None):
            boxes[instruction.args[1]] = box
    return boxes


def chest_positions(map_code: str) -> dict[int, tuple[float, float]]:
    """N° de coffre (bit de la table) → (x, z) dans la carte `map_code`."""
    import extract_rom_data
    from rom3ds import Game
    rom = extract_rom_data.Rom(Game())
    numbers = extract_rom_data.read_map_objects(rom.crc_pack("mrobj", "{}obj.dat")[map_code])
    boxes = chest_boxes(rom.map_scripts[map_code][0])
    return {chest: boxes[local] for local, chest in numbers.items() if local in boxes}


def main(argv: list[str]) -> None:
    if argv[:1] == ["where"]:
        print(tuple(round(value, 1) for value in where()))
    elif argv[:1] == ["goto"]:
        end = goto(float(argv[1]), float(argv[2]), int(argv[3]) if len(argv) > 3 else 25)
        print("arrivé en", tuple(round(value, 1) for value in end))
    elif argv[:1] == ["chests"]:
        for chest, (x, z) in sorted(chest_positions(argv[1]).items()):
            print(f"coffre {chest} : x {x:.1f}, z {z:.1f}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
