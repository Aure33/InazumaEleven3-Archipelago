"""Tests des lecteurs de tables d'extract_rom_data.py, sur des octets fabriqués (pas de ROM)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from extract_rom_data import (
    COMMAND_SIZE,
    ITEM_SIZE,
    TEAM_SIZE,
    chest_content,
    read_chapter_starts,
    read_command_names,
    read_items,
    read_shops,
    read_teams,
    read_treasure,
)
from level5 import scramble


def item_record(name: bytes, category: int, technique: int, price: int) -> bytes:
    record = bytearray(ITEM_SIZE)
    record[:len(name)] = name
    record[29] = category
    struct.pack_into("<HH", record, 30, technique, price)
    return scramble(bytes(record))


def test_items_are_unscrambled_and_reserved_slots_skipped() -> None:
    data = (scramble(bytes(ITEM_SIZE)) + item_record(b"Milk", 1, 0, 10) + item_record(b"Eau min\xbarale", 1, 0, 20)
            + item_record("システム予約".encode("cp932"), 0, 0, 0) + item_record(b"Monkey Turn", 0x0F, 119, 200))
    items = read_items(data)
    assert sorted(items) == [1, 2, 4]
    assert (items[1].name, items[1].category, items[1].price) == ("Milk", 1, 10)
    assert items[2].name == "Eau minérale"
    assert (items[4].technique, items[4].price) == (119, 200)


def test_command_names_by_text_slot() -> None:
    data = bytearray(COMMAND_SIZE * 3)
    struct.pack_into("<H", data, COMMAND_SIZE * 1 + 24, 2)
    strings = bytearray(32 * 3)
    strings[64:69] = b"Feint"
    assert read_command_names(bytes(data), bytes(strings)) == {1: "Feint"}


def test_teams() -> None:
    pkh = b"PackNum 20080626".ljust(0x30, b"\0") + struct.pack("<2I", 1, 7)
    pkb = b"Inazuma National".ljust(TEAM_SIZE, b"\0") + b"Royal Academy".ljust(TEAM_SIZE, b"\0")
    assert read_teams(pkh, pkb) == {1: "Inazuma National", 7: "Royal Academy"}


def test_treasure_and_chest_content() -> None:
    data = struct.pack("<I", 3).ljust(16, b"\0")
    data += bytes(16) + struct.pack("<8H", 97, 1, 0, 0, 0, 0, 0, 0) + struct.pack("<8H", 0, 0, 12, 3, 0, 0, 0, 0)
    chests = read_treasure(data)
    assert sorted(chests) == [2, 3]
    assert chest_content(chests[2]) == (97, 1)
    assert chest_content(chests[3]) is None  # paire 0 vide : rien (IZ_TYPE = 0)


def test_quantity_zero_gives_one() -> None:
    assert chest_content([(5, 0), (0, 0), (0, 0), (0, 0)]) == (5, 1)


def test_shops() -> None:
    data = bytes(64) + struct.pack("<32H", 9, 1, *([0] * 30))
    assert read_shops(data) == {1: [9, 1]}


def test_chapter_starts_stop_at_debug() -> None:
    text = "---章スタート---\r\neve31010000.ssd,１章\r\neve31120000.ssd,プロローグ\r\n---デバッグ---\r\neve39010000.ssd,x\r\n"
    assert read_chapter_starts(text.encode("cp932")) == [(31010000, "１章"), (31120000, "プロローグ")]
