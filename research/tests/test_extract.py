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
    data = bytes(70) + struct.pack("<35H", 9, 1, *([0] * 33)) + struct.pack("<35H", 12, *([0] * 33), 20)
    assert read_shops(data) == {1: [9, 1], 2: [12, 20]}


def test_chapter_starts_stop_at_debug() -> None:
    text = "---章スタート---\r\neve31010000.ssd,１章\r\neve31120000.ssd,プロローグ\r\n---デバッグ---\r\neve39010000.ssd,x\r\n"
    assert read_chapter_starts(text.encode("cp932")) == [(31010000, "１章"), (31120000, "プロローグ")]


def test_scene_chapters_follow_the_debug_list() -> None:
    from extract_rom_data import scene_chapters

    text = "-debug-\n39020000\n-event-\n32500100\n32010100\n32500120\n32120100\n32020100\n"
    assert scene_chapters(text) == {32500100: 1, 32010100: 1, 32500120: 1, 32120100: 0, 32020100: 2}


def test_chapter_start() -> None:
    from extract_rom_data import chapter_start

    assert chapter_start(31010000) == 1
    assert chapter_start(31120000) == 0  # prologue
    assert chapter_start(31200000) is None
    assert chapter_start(31010001) is None


def test_date_maps_sources() -> None:
    from extract_rom_data import Mention, date_maps

    mentions = [Mention(2, False, frozenset({"mr19b01"})), Mention(2, False, frozenset({"mr19b02"})),
                Mention(1, False, frozenset({"mr19b02"})), Mention(5, False, frozenset({"mr21b01"}))]
    dated = date_maps(["mr19b01", "mr19b02", "mr19b03", "mr21b01", "mr16b20", "mr88b41"], mentions, {"mr16b20"})
    assert dated["mr19b01"] == (2, "cité")
    assert dated["mr19b02"] == (2, "cité")  # pas avant le chapitre de son groupe
    assert dated["mr19b03"] == (2, "région")
    assert dated["mr16b20"] == (11, "après la fin")
    assert dated["mr88b41"] == (1, "vu en jeu")


def test_spread_dates_takes_the_latest_neighbour_and_skips_keys() -> None:
    from extract_rom_data import spread_dates

    links = {"mr01b01": [("mr01b02", 0)], "mr02b01": [("mr01b02", 0), ("mr02b02", 77)]}
    out = spread_dates({"mr01b01": (1, "cité"), "mr02b01": (4, "cité")}, links)
    assert out["mr01b02"] == (4, "voisin")
    assert "mr02b02" not in out


def test_map_links_and_chest_links() -> None:
    from extract_rom_data import chest_links, map_links
    from ssd import Instruction

    code = [Instruction(1, 0x4027, (1,) * 25, tuple([0] * 25)), Instruction(2, 0x4020, (), ()),
            Instruction(3, 0x4021, (1, 1, 1, 1), (4, 2, 0, 1)), Instruction(4, 0x4021, (1,) * 24, tuple([0] * 22 + [85, 0]))]
    texts = {1: [(12, b"mr07b03")], 4: [(7, b"mr19i08")]}
    assert map_links(code, texts) == [("mr07b03", 0), ("mr19i08", 85)]
    assert [link.args[1] for link in chest_links(code)] == [2]


def test_closed_entrances() -> None:
    from extract_rom_data import NOT_RIGHT_NOW, STORY_STEP, closed_exits, closed_zones, reach_chapters
    from ssd import Instruction

    chapter = [Instruction(1, 0x3001, (0, 0), (136, 4118)), Instruction(2, 0x7005, (0, 0), (STORY_STEP, 41200)),
               Instruction(3, 0x7003, (0, 0), (4, 267)), Instruction(4, 0x401D, (), ()),
               Instruction(5, 0x2018, (0,), (NOT_RIGHT_NOW,)),
               Instruction(6, 0x3001, (0, 0), (137, 4118)), Instruction(7, 0x7003, (0, 0), (8, 300)),
               Instruction(8, 0x401D, (), ()), Instruction(9, 0x2018, (0,), (32_010_100,))]
    zones = closed_zones(chapter)
    assert zones == {267: 41200}

    def box(number: int, x: int) -> Instruction:
        return Instruction(number, 0x4020, (), (7, x, 0, 0, 10, 10, 10, 0, 0))

    room = [box(1, 100), Instruction(2, 0x4021, (), (1, 267, 0, 1)), box(3, 105), Instruction(4, 0x4021, (), (0,) * 24),
            box(5, 500), Instruction(6, 0x4021, (), (0,) * 24)]
    texts = {4: [(0, b"mr19b02")], 6: [(0, b"mr19b01")]}
    assert closed_exits(room, texts, zones) == {"mr19b02": 41200}
    assert closed_exits(room, {4: [(0, b"mr19b02")], 6: [(0, b"mr19b02")]}, zones) == {}  # l'autre porte est ouverte

    links = {"mr07b03": [("mr19b02", 0), ("mr19b01", 0)], "mr19b02": [("mr19b03", 0), ("mr01i19", 78)]}
    assert reach_chapters("mr07b03", 1, links, {("mr07b03", "mr19b02"): 4}) == {
        "mr07b03": 1, "mr19b01": 1, "mr19b02": 4, "mr19b03": 4}


def test_map_objects() -> None:
    from extract_rom_data import read_map_objects

    record = bytearray(56)
    record[0], record[1] = 2, 3
    struct.pack_into("<I", record, 0x28, 192)
    other = bytearray(56)
    other[0], other[1] = 1, 1
    assert read_map_objects(struct.pack("<I", 2).ljust(16, b"\0") + bytes(other) + bytes(record)) == {2: 192}


def test_minimap_names() -> None:
    from extract_rom_data import minimap_names
    from ssd import Instruction

    code = [Instruction(20, 0x4037, (), ())]
    assert minimap_names(code, {20: [(3, b"Future - Street"), (2, b"mr88b41_mn")]}) == {"mr88b41": "Future - Street"}


def test_exchange_script_opens_a_region_or_a_team() -> None:
    from extract_rom_data import read_exchange
    from ssd import Instruction

    region = [Instruction(1, 0x4054, (1, 1, 1), (1, 6, 6)), Instruction(2, 0x4054, (1, 1, 1), (127, 127, 65542)),
              Instruction(3, 0x40A5, (1, 1), (31, 1))]
    exchange = read_exchange(35500001, region, ["You can now go to Osaka."])
    assert (exchange.item, exchange.regions, exchange.teams, exchange.min_step) == (31, (6,), (), None)
    ticket = [Instruction(1, 0x7006, (1, 6), (50000, 65541)), Instruction(2, 0x40BE, (1, 1, 1, 1), (7, 2, 0, 0)),
              Instruction(3, 0x40A5, (1, 1), (41, 1))]
    exchange = read_exchange(35500011, ticket, [])
    assert (exchange.item, exchange.regions, exchange.teams, exchange.min_step) == (41, (), (7,), 50000)
    assert read_exchange(1, [Instruction(1, 0x404B, (1, 1), (5, 1))], []) is None


def test_item_operations_skip_variable_items() -> None:
    from extract_rom_data import item_operations
    from ssd import Instruction

    code = [Instruction(1, 0x404B, (1, 1), (96, 1)), Instruction(2, 0x409D, (5, 1), (0, 1)),
            Instruction(3, 0x40A5, (1, 1), (88, 1))]
    assert item_operations(code) == [("donne", 96), ("retire", 88)]


def test_reachable_avoids_the_door_side() -> None:
    from extract_rom_data import reachable

    links = {"a": [("b", 0)], "b": [("a", 0), ("c", 0), ("d", 80)], "c": []}
    assert reachable("b", links, avoid=["a"]) == {"b", "c"}


def test_world_map_spots_and_regions() -> None:
    from extract_rom_data import region_flag, spot_region, world_map_spots
    from ssd import Instruction

    code = [Instruction(1, 0x600D, (1, 1), (2, 43)), Instruction(2, 0x4019, (1,), (22,)),
            Instruction(3, 0x600D, (1, 1, 1), (2, 1, 2)), Instruction(4, 0x4019, (1,), (50,))]
    texts = {2: [(1, b"mr09b01")], 4: [(1, b"mr88b04")]}
    assert world_map_spots(code, texts) == {43: ["mr09b01"]}
    assert spot_region(43) == 2 and spot_region(22) == 1 and spot_region(232) == 11
    assert region_flag(2) == 2 and region_flag(11) == 211


def test_opened_flags_skip_debug_functions() -> None:
    from extract_rom_data import opened_flags
    from ssd import Instruction

    code = [Instruction(1, 0x3001, (1, 1), (1, 8192)), Instruction(2, 0x4054, (1, 1, 1), (1, 9, 9)),
            Instruction(3, 0x3001, (1, 1), (1, 8193)), Instruction(4, 0x3070, (3,), (63,)),
            Instruction(5, 0x4054, (1, 1, 1), (1, 2, 2)), Instruction(6, 0x4054, (1, 1, 5), (20, 20, 65542))]
    assert opened_flags(code, {4: [(1, "■dbg_地図開示".encode("cp932"))]}) == {9}


def test_spot_events_follow_the_local_function() -> None:
    from extract_rom_data import spot_events
    from ssd import Instruction

    code = [Instruction(1, 0x3001, (1, 1, 1), (31, 0x201E, 25)), Instruction(2, 0x4054, (5, 5, 5), (25, 25, 65542)),
            Instruction(3, 0x3001, (1, 1), (59, 4119)), Instruction(4, 0x201E, (1,), (30,)),
            Instruction(5, 0x4054, (1, 1, 5), (27, 27, 65542)), Instruction(6, 0x4054, (1, 1, 1), (1, 213, 213)),
            Instruction(7, 0x4054, (1, 1, 1), (-1, 213, 213)), Instruction(8, 0x4054, (1, 1, 1), (-1, 276, 276))]
    assert spot_events(code, {}) == [(30, True), (27, True), (-213, True), (-213, False), (276, False)]


def test_lasting_chapter_waits_for_the_reopening() -> None:
    from extract_rom_data import lasting_chapter

    assert lasting_chapter([(4, True)]) == 4
    assert lasting_chapter([(6, True), (6, False), (8, True)]) == 8
    assert lasting_chapter([(9, True), (10, False), (10, True)]) == 9
    assert lasting_chapter([(6, True), (6, False)]) is None
    assert lasting_chapter([]) is None
