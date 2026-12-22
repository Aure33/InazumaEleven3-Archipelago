"""Tests de state_ram.py sur une mémoire fabriquée (pas d'état du jeu)."""
import struct
import sys
import zipfile
from pathlib import Path

import pytest
import zstandard

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from state_ram import CHEST_COUNT, KNOWN, MAP, MAP_COPY, ROUTE_SIZE, ROUTES, StateMemory, decode_route, find_fcram


def fake_core(shift: int) -> bytes:
    core = bytearray(shift + ROUTES + 0x1000)
    core[shift + CHEST_COUNT:shift + CHEST_COUNT + 4] = struct.pack("<I", 1024)
    for place in (MAP, MAP_COPY):
        core[shift + place:shift + place + 8] = b"mr19b01\0"
    struct.pack_into("<H", core, shift + ROUTES + 2 * 3, 2)
    struct.pack_into("<I", core, shift + ROUTES + KNOWN, 0b1000110)
    return bytes(core)


def test_reads_the_memory_of_a_state(tmp_path: Path) -> None:
    inner = zstandard.compress(fake_core(0x123))
    path = tmp_path / "x.State"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("Core.bin.zst", zstandard.compress(struct.pack("<I", len(inner)) + inner))
    memory = StateMemory(path)
    assert memory.read(MAP, 7) == b"mr19b01"
    assert decode_route(memory.read(ROUTES, ROUTE_SIZE)) == ({3: 2}, [1, 2, 6])


def test_unknown_memory_is_refused() -> None:
    with pytest.raises(ValueError):
        find_fcram(bytes(0x1000))
