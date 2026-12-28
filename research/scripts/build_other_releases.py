"""Génère worlds/inazuma_eleven_3/other_releases.py : ce que *Bomb Blast* et *Lightning Bolt* changent (#91, C91), et
shop_items.py : le nom et la place en mémoire des articles des boutiques (#108, C104).

    research/.venv/bin/python research/scripts/build_other_releases.py          # écrit le fichier
    research/.venv/bin/python research/scripts/build_other_releases.py --check  # vérifie qu'il est à jour

Le world est fait à partir de *Team Ogre Attacks!* (`build_world_data.py`). Les deux autres cartouches lisent leurs
propres données (`inazuma3/`). Le script s'arrête si l'une diffère de l'autre, si un coffre ou une boutique change de
carte, ou si une étape de l'histoire utilisée par le world manque : ces cas demanderaient une décision.
"""
from __future__ import annotations

import runpy
import struct
import sys
from typing import NamedTuple

from build_world_data import OUTPUT, chest_places, gift_rows, shop_rows
from extract_rom_data import Rom
from level5 import unscramble
from rom3ds import LANGS, Game, OtherGame
from ssd import Instruction
from story_steps import Story

TARGET = OUTPUT.with_name("other_releases.py")
ITEMS_TARGET = OUTPUT.with_name("shop_items.py")
RECORD, NAME = 44, 29
"""item.dat : fiche de 44 octets brouillée (C8), nom dans les 29 premiers."""
LANGUAGE_ITEM = 48
"""Concert Ticket : jamais vendu, un nom par langue ; il dit au client quelle langue est jouée."""
REGION_MAPS = range(31, 36)
ROUTE_ENTRY, ROUTE_TEAM = 94, 10
"""PracticeGame1F.dat : 94 octets par case, u16 équipe à +10 (research/matchs_amicaux.md)."""
CAPTAIN_PLACES = (*range(1, 7), *range(9, 16))


class Changes(NamedTuple):
    missing: tuple[int, ...]
    contents: dict[int, tuple[tuple[int, int], ...]]
    positions: dict[int, tuple[float, float]]
    goods: dict[int, tuple[tuple[int, int, str], ...]]
    captains: dict[int, int]
    added: tuple[int, ...]


def item_names(rom: Rom, lang: str) -> dict[int, bytes]:
    """Objet → nom brut, pour les fiches qui en ont un : le jeu ne garde que celles-là en mémoire (C104)."""
    table = rom.get("logic/item.dat", lang)
    names = [unscramble(table[start:start + RECORD])[:NAME].rstrip(b"\0") for start in range(0, len(table), RECORD)]
    return {number: name for number, name in enumerate(names) if name}


def options(rom: Rom, chest: int) -> tuple[tuple[int, int], ...]:
    """Ce qu'un coffre peut donner (objet, quantité). Neuf coffres ont deux paires, sans doute une par version
    (IE2 C16) : le client accepte l'une ou l'autre."""
    return tuple(dict.fromkeys((item, quantity or 1) for item, quantity in rom.treasure.get(chest, ()) if item))


def captains(rom: Rom) -> dict[int, int]:
    """Équipe → case du parcours des capitaines."""
    route = rom.get("logic/PracticeGame1F.dat", "en")
    return {struct.unpack_from("<H", route, place * ROUTE_ENTRY + ROUTE_TEAM)[0]: place for place in CAPTAIN_PLACES}


def constants(code: list[Instruction]) -> set[int]:
    return {value for ins in code for kind, value in zip(ins.types, ins.args, strict=False) if kind == 1}


def compare(ogre: Rom, other: Rom, world: dict) -> Changes:
    chests = {chest.number: chest.map for chest in world["CHESTS"]}
    missing = tuple(sorted(chests.keys() - other.chests.keys()))
    kept = {number: room for number, room in chests.items() if number not in missing}
    moved = {number: other.chests[number].maps for number, room in kept.items() if other.chests[number].maps != [room]}
    region_maps = {ogre.items["en"][number].name: number for number in REGION_MAPS}
    shops = {row[0]: row for row in shop_rows(other, region_maps)}
    goods = {}
    for shop in world["SHOPS"]:
        room, sold = shops[shop.number][1], shops[shop.number][-1][:len(shop.goods)]
        if room != shop.map or len(sold) < len(shop.goods):
            raise SystemExit(f"boutique {shop.number} différente : {room}, {len(sold)} articles")
        if sold != shop.goods:
            goods[shop.number] = sold
    known = set().union(*(constants(other.script_texts(n)[0]) for n in other.eve if 31_010_000 <= n < 33_000_000))
    lost = [row.name for row in (*world["STORY_MATCHES"], *world["STORY_GIFTS"]) if row.story_step not in known]
    if moved or lost or gift_rows(other, Story(other)) != gift_rows(ogre, Story(ogre)):
        raise SystemExit(f"coffres déplacés {moved}, étapes absentes {lost}, ou dons différents")
    places = dict(chest_places(other, kept))
    theirs = captains(other)
    return Changes(
        missing,
        {number: options(other, number) for number in kept if options(other, number) != options(ogre, number)[:1]},
        {number: place for number, place in places.items() if place != world["CHEST_POSITIONS"].get(number)},
        goods,
        {place: theirs[team] for team, place in captains(ogre).items() if theirs[team] != place},
        tuple(sorted(item_names(other, "en").keys() - item_names(ogre, "en").keys())))


def shop_items(ogre: Rom, others: list[Rom], world: dict, changes: Changes) -> dict[int, tuple[int, tuple[bytes, ...]]]:
    """Article → (rang dans la table en mémoire de Team Ogre Attacks!, noms par langue)."""
    sold = {good[0] for shop in world["SHOPS"] for good in changes.goods.get(shop.number, ()) + shop.goods}
    if LANGUAGE_ITEM in sold:
        raise SystemExit("LANGUAGE_ITEM est vendu")
    names = {lang: item_names(ogre, lang) for lang in LANGS}
    ranks = {item: rank for rank, item in enumerate(names["en"])}
    for rom in (ogre, *others):
        for lang in LANGS:
            found = item_names(rom, lang)
            added = set(changes.added) if rom is not ogre else set()
            if found.keys() - added != ranks.keys() or any(found[n] != names[lang][n] for n in (*sold, LANGUAGE_ITEM)):
                raise SystemExit(f"articles différents ({lang})")
    return {item: (ranks[item], tuple(names[lang][item] for lang in LANGS)) for item in sorted(sold | {LANGUAGE_ITEM})}


def items_content(items: dict[int, tuple[int, tuple[bytes, ...]]]) -> str:
    return "\n".join([
        '"""The goods of the shops in the game\'s table of items, generated by research/scripts/build_other_releases.py from',
        'the ROMs: do not edit by hand.',
        '"""',
        "",
        f"LANGUAGE_ITEM = {LANGUAGE_ITEM}",
        '"""Never sold, and named differently in each language."""',
        "",
        "SHOP_ITEMS: dict[int, tuple[int, tuple[bytes, bytes, bytes]]] = {",
        "    # item number: (rank in the table of Team Ogre Attacks!, English, French and German names)",
        *[f"    {number}: {found!r}," for number, found in items.items()],
        "}",
        "",
    ])


def content(changes: Changes) -> str:
    return "\n".join([
        '"""What Bomb Blast and Lightning Bolt change in location_data.py (Team Ogre Attacks!), generated by',
        'research/scripts/build_other_releases.py from the ROMs: do not edit by hand. Both releases change the same things.',
        '"""',
        "",
        f"MISSING_CHESTS: tuple[int, ...] = {changes.missing!r}",
        '"""Chests of the world these releases do not have."""',
        "",
        "CHEST_CONTENTS: dict[int, tuple[tuple[int, int], ...]] = {",
        "    # chest number: (item number, quantity) it may give; two when the releases may differ",
        *[f"    {number}: {found!r}," for number, found in sorted(changes.contents.items())],
        "}",
        "",
        "CHEST_POSITIONS: dict[int, tuple[float, float]] = {",
        "    # chest number: (x, z) on its map",
        *[f"    {number}: {place!r}," for number, place in sorted(changes.positions.items())],
        "}",
        "",
        "SHOP_GOODS: dict[int, tuple[tuple[int, int, str], ...]] = {",
        "    # shop number: (item number, price, name) of its goods, cheapest first",
        *[line for number, sold in sorted(changes.goods.items())
          for line in (f"    {number}: (", *[f"        {good!r}," for good in sold], "    ),")],
        "}",
        "",
        "CAPTAIN_PLACES: dict[int, int] = {",
        "    # place of a captain's team on the Exhibition Route in Team Ogre Attacks!: its place in these releases",
        *[f"    {place}: {other}," for place, other in sorted(changes.captains.items())],
        "}",
        "",
        f"ADDED_ITEMS: tuple[int, ...] = {changes.added!r}",
        '"""Items that have a name in these releases only."""',
        "",
    ])


def main(argv: list[str]) -> None:
    world = runpy.run_path(str(OUTPUT))
    with Game() as game, OtherGame("bomb") as bomb, OtherGame("bolt") as bolt:
        ogre, others = Rom(game), [Rom(bomb), Rom(bolt)]
        found = [compare(ogre, other, world) for other in others]
        if any(changes != found[0] for changes in found):
            raise SystemExit("Bomb Blast et Lightning Bolt diffèrent")
        texts = {TARGET: content(found[0]), ITEMS_TARGET: items_content(shop_items(ogre, others, world, found[0]))}
    for target, text in texts.items():
        if argv[:1] != ["--check"]:
            target.write_text(text, encoding="utf-8")
            print(f"écrit {target}")
        elif not target.exists() or target.read_text(encoding="utf-8") != text:
            raise SystemExit(f"{target} n'est pas à jour : relancer build_other_releases.py")
    if argv[:1] == ["--check"]:
        print("à jour")


if __name__ == "__main__":
    main(sys.argv[1:])
