"""Lit la mémoire du jeu dans un état BizHawk sauvegardé, sans lancer l'émulateur (C81).

Un `.State` est un zip ; `Core.bin.zst` (zstd) contient u32 taille + l'état du cœur Encore, lui-même en zstd (environ
300 Mio). La FCRAM y est d'un seul tenant, à une position qui change d'un état à l'autre : on la retrouve par le code de
la carte en cours et sa copie (0x72DF008 / 0x72DF3B8) et le nombre de coffres (0x72DEA38).

    research/.venv/bin/python research/scripts/state_ram.py read <état> <offset FCRAM hex> <octets>
    research/.venv/bin/python research/scripts/state_ram.py routes <état>…    # parcours de compétition
"""
from __future__ import annotations

import io
import re
import struct
import sys
import zipfile
from pathlib import Path

import zstandard
from paths import RESEARCH_DIR

STATES = RESEARCH_DIR / "states"
STEP, CHEST_COUNT, MAP, MAP_COPY = 0x72D5018, 0x72DEA38, 0x72DF008, 0x72DF3B8

ROUTES, ROUTE_SIZE, ROUTE_COUNT, CASES = 0x72E8718, 0x58, 10, 34
KNOWN = 0x48
"""Parcours k = ROUTES + k × ROUTE_SIZE : 34 u16 (une valeur par case), puis à +0x48 le masque des équipes connues."""


def unpack(data: bytes) -> bytes:
    return zstandard.ZstdDecompressor().stream_reader(io.BytesIO(data), read_across_frames=False).read()


def find_fcram(core: bytes) -> int:
    """Position de l'offset FCRAM 0 dans l'état décompressé."""
    for match in re.finditer(rb"mr\d\d[a-z]\d\d\0", core):
        start = match.start() - MAP
        if (start + ROUTES >= 0 and core[start + CHEST_COUNT:start + CHEST_COUNT + 4] == struct.pack("<I", 1024)
                and core[start + MAP_COPY:start + MAP_COPY + 8] == match.group()):
            return start
    raise ValueError("mémoire du jeu introuvable dans cet état")


class StateMemory:
    def __init__(self, path: Path) -> None:
        with zipfile.ZipFile(path) as archive:
            outer = unpack(archive.read("Core.bin.zst"))
        size = struct.unpack_from("<I", outer)[0]
        self._core = unpack(outer[4:4 + size])
        self._start = find_fcram(self._core)

    def read(self, offset: int, size: int) -> bytes:
        return self._core[self._start + offset:self._start + offset + size]


def decode_route(data: bytes) -> tuple[dict[int, int], list[int]]:
    """(valeurs non nulles par case, cases connues) d'un parcours de ROUTE_SIZE octets."""
    values = struct.unpack_from(f"<{CASES}H", data)
    known = struct.unpack_from("<Q", data, KNOWN)[0]
    return {i: v for i, v in enumerate(values) if v}, [i for i in range(CASES) if known >> i & 1]


def main(argv: list[str]) -> None:
    if len(argv) == 4 and argv[0] == "read":
        print(StateMemory(STATES / f"{argv[1]}.State").read(int(argv[2], 16), int(argv[3])).hex(" "))
    elif len(argv) >= 2 and argv[0] == "routes":
        for name in argv[1:]:
            memory = StateMemory(STATES / f"{name}.State")
            print(name, "étape", struct.unpack("<I", memory.read(STEP, 4))[0])
            for route in range(ROUTE_COUNT):
                values, known = decode_route(memory.read(ROUTES + route * ROUTE_SIZE, ROUTE_SIZE))
                if values or known:
                    print(f"  parcours {route} : valeurs {values}, connues {known}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
