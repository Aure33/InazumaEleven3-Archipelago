"""Génère worlds/inazuma_eleven_3/location_data.py à partir du jeu 3DS *Team Ogre Attacks!* (issue #12).

    research/.venv/bin/python research/scripts/build_world_data.py          # écrit le fichier
    research/.venv/bin/python research/scripts/build_world_data.py --check  # vérifie qu'il est à jour

Repris de l'outil d'IE2. Seuls des noms officiels anglais et des nombres vont dans le fichier généré. Sources :
`extract_rom_data.Rom` (coffres, cartes, carte générale, objets, C17–C23) et `story_steps.Story` (matchs, C24).
Choix (D17–D25) : coffres de l'histoire seulement ; un coffre sans chapitre, d'après la fin, ou d'une région ouverte
par une scène annexe n'est pas un lieu (D22, D24) ; un coffre d'une région ouverte par une carte de région l'exige
(D23) ; un coffre derrière une porte exige sa clé ; un coffre d'un lieu qu'un capitaine ouvre dans les trois versions
(`captains.py`) est un lieu de l'option captain_chests (D51).
"""
from __future__ import annotations

import struct
import sys
from collections import Counter

from captains import Access, all_releases
from extract_rom_data import AFTER_ENDING, CATEGORIES, REPO, Rom, read_map_objects
from level5 import unscramble
from rom3ds import Game
from story_steps import STORY_MATCHES, Scene, Story, step_after
from walk import chest_boxes

OUTPUT = REPO / "worlds" / "inazuma_eleven_3" / "location_data.py"
KINDS = {0x01: "heal", 0x02: "heal", 0x03: "heal", 0x0E: "formation", 0x0F: "manual", 0x11: "formation",
         0x12: "manual", 0x15: "kit", 0x16: "boots", 0x17: "gloves", 0x18: "bracelet", 0x19: "pendant"}
REGION_MAPS = (31, 32, 33, 34, 35)
"""Map of Osaka, Naniwa Land, Nara, Okinawa, Fukuoka : ouvrent une région de la carte du Japon (C20)."""
DOOR_KEYS = (77, 78, 79, 80)
"""Club room key, Gym key, Sweet shop key, Laboratory key : vérifiées par une porte (C21)."""
TOKENS = (97, 98, 99)
POINT_ITEMS = {512: "Friendship Points", 513: "Prestige Points"}
LAST_CHAPTER = 10
ITEM_SIZE = 44
"""item.dat : 44 octets par objet, brouillés (C8) ; prix u16 à +32."""
SHOP_LINK_BASE = 400
"""0x4021 (8, 400 + n°) dans le script d'une carte : le comptoir de la boutique n° de shop.dat."""
SHOP_GOODS = 8
"""Articles retenus par boutique, les moins chers d'abord (option shop_checks)."""
KEPT_GIFTS = (0x09, 0x0C, 0x15)
"""Catégories d'item.dat d'un don que le joueur garde (cahiers, objets de quête, maillot) : le lieu donne du filler."""
UNIFORM = 0x15
"""Un maillot redonné par une scène plus tardive n'est pas un 2e lieu."""
CHOICE_GIFTS = {32101300: "Pendant"}
"""Scène où le joueur choisit un seul des objets donnés (C56) : un lieu, tous les objets dans le pool."""


def region_maps_needed(rom: Rom, code: str, region_maps: dict[str, int]) -> tuple[str, ...] | None:
    """Cartes de région qui ouvrent la région de `code` ; None si elle s'ouvre par une scène annexe (D24)."""
    requirement = rom.region_requirements.get(code, "")
    if not requirement:
        return ()
    needed = tuple(sorted(requirement.split(", ")))
    return needed if all(part in region_maps for part in needed) else None


def shop_rows(rom: Rom, region_maps: dict[str, int]) -> list[tuple]:
    """Les boutiques à comptoir d'un lieu de l'histoire : (n°, pièce, nom, chapitre, cartes de région, articles).
    Les cartes de région et les clés vendues ne sont pas des articles à chercher (progression, D23)."""
    data = rom.get("logic/item.dat", "en")

    def price(number: int) -> int:
        return struct.unpack_from("<H", unscramble(data[number * ITEM_SIZE:(number + 1) * ITEM_SIZE]), 32)[0]

    rooms = {}
    for code, (instructions, _) in sorted(rom.map_scripts.items()):
        for instruction in instructions:
            if instruction.opcode == 0x4021 and instruction.args[:1] and instruction.args[0] == 8:
                rooms[instruction.args[1] - SHOP_LINK_BASE] = code
    names = rom.shop_names["en"]
    named: Counter[str] = Counter()
    rows = []
    for number, room in sorted(rooms.items()):
        maps_needed = region_maps_needed(rom, room, region_maps)
        if maps_needed is None:
            continue
        chapter = rom.map_chapters.get(room, (None, ""))[0]
        if maps_needed:
            chapter = chapter if chapter is not None and chapter < AFTER_ENDING else 1
        elif chapter is None or not 1 <= chapter <= LAST_CHAPTER:
            continue
        goods = sorted({item for item in rom.shops.get(number, []) if item not in REGION_MAPS + DOOR_KEYS},
                       key=lambda item: (price(item), item))[:SHOP_GOODS]
        named[names[number]] += 1
        title = names[number] + (f" {named[names[number]]}" if named[names[number]] > 1 else "")
        rows.append((number, room, title, chapter, maps_needed,
                     tuple((item, price(item), rom.items["en"][item].name) for item in goods)))
    return rows


def scene_step(scene: Scene, scenes: dict[int, Scene]) -> int:
    """Étape que la scène, ou la scène qu'elle enchaîne, règle : le don est alors fait (C56)."""
    pending = [scene]
    while pending:
        current = pending.pop(0)
        if current.steps:
            return max(current.steps)
        pending += [scenes[number] for number in current.scenes if number in scenes]
    raise ValueError(f"scène {scene.number} : aucune étape après le don")


def gift_rows(rom: Rom, story: Story) -> list[tuple]:
    """Les dons de l'histoire : (nom du lieu, n°, objets possibles, chapitre, étape, dans le pool).
    Le n° est celui de l'objet, plus 1000 si une scène plus tardive donne le même."""
    items = rom.items["en"]
    scenes = {scene.number: scene for scene in story.scenes}
    seen: Counter[int] = Counter()
    rows = []
    for scene in story.scenes:
        if not scene.gifts or not 1 <= scene.chapter <= LAST_CHAPTER:
            continue
        choice = CHOICE_GIFTS.get(scene.number)
        found = list(dict.fromkeys(scene.gifts))  # plusieurs variantes d'une scène donnent le même objet une fois
        for gift in [tuple(found)] if choice else [(number,) for number in found]:
            first = items[gift[0]]
            if seen[gift[0]] and first.category == UNIFORM:
                continue
            label = choice or first.name
            name = f"{label} Gift" + (f" ({seen[gift[0]] + 1})" if seen[gift[0]] else "")
            rows.append((name, gift[0] + 1000 * seen[gift[0]], gift, scene.chapter, scene_step(scene, scenes),
                         first.category not in KEPT_GIFTS))
            seen[gift[0]] += 1
    return rows


def chest_places(rom: Rom, chests: dict[int, str]) -> list[tuple[int, tuple[float, float]]]:
    """(n° du coffre, (x, z)) des coffres (n° → carte) dont la boîte est lue dans le script de leur carte (C41)."""
    packs = rom.crc_pack("mrobj", "{}obj.dat")
    places = {}
    for code in sorted(set(chests.values())):
        boxes = chest_boxes(rom.map_scripts[code][0])
        for local, chest in read_map_objects(packs[code]).items():
            if chests.get(chest) == code and local in boxes:
                places[chest] = tuple(round(value, 1) for value in boxes[local])
    return sorted(places.items())


def kind_of(number: int, category: int) -> str:
    if number in REGION_MAPS or number in DOOR_KEYS:
        return "key"
    if number in TOKENS:
        return "token"
    if category in (0x09, 0x0C):
        return "story"
    return KINDS.get(category, CATEGORIES.get(category, "other"))


def build(rom: Rom, story: Story, captains: dict[str, Access]) -> str:
    items = rom.items["en"]
    door_keys = {}
    for _, _, key, behind in rom.doors:
        for chest in behind:
            door_keys.setdefault(chest, set()).add(key)
    region_maps = {name: number for number, name in ((n, items[n].name) for n in REGION_MAPS)}

    chests = []
    for chest in rom.chests.values():
        if chest.content is None:
            continue
        requirement = rom.region_requirements.get(chest.maps[0], "")
        if chest.maps[0] in captains:
            continue  # ajoutés à la fin : les noms des autres lieux ne changent pas
        if requirement:
            maps_needed = tuple(sorted(requirement.split(", ")))
            if not all(part in region_maps for part in maps_needed):
                continue  # région ouverte par une scène annexe : pas un lieu (D24)
            chapter = chest.chapter if chest.chapter is not None and chest.chapter < AFTER_ENDING else 1
        else:
            if chest.chapter is None or chest.chapter >= AFTER_ENDING:
                continue  # sans chapitre ou après la fin : pas un lieu (D22)
            maps_needed, chapter = (), chest.chapter
        chests.append((chest, chapter, maps_needed, tuple(sorted(door_keys.get(chest.number, ())))))

    behind_captains = [(chest, captains[chest.maps[0]].chapter, (), tuple(sorted(door_keys.get(chest.number, ()))))
                       for chest in rom.chests.values() if chest.content is not None and chest.maps[0] in captains]

    gifts = gift_rows(rom, story)
    pool_numbers = {chest.content[0] for chest, *_ in chests} | set(REGION_MAPS) | set(DOOR_KEYS)
    pool_numbers |= {number for *_, numbers, _, _, shuffled in gifts if shuffled for number in numbers}
    base_names = Counter(items[n].name for n in pool_numbers if n in items and n not in POINT_ITEMS)

    def item_name(number: int) -> str:
        name = items[number].name
        return f"{name} ({number})" if base_names[name] > 1 else name

    captain_numbers = {chest.content[0] for chest, *_ in behind_captains} - pool_numbers - POINT_ITEMS.keys()
    taken = {items[n].name for n in pool_numbers if n in items}
    if any(items[n].name in taken for n in captain_numbers):
        raise SystemExit("un objet derrière un capitaine porte le nom d'un autre")
    pool_numbers |= captain_numbers

    item_rows = {item_name(n): (n, kind_of(n, items[n].category)) for n in sorted(pool_numbers)
                 if n in items and n not in POINT_ITEMS}
    points = {}

    def content_name(number: int, quantity: int) -> str:
        if number in POINT_ITEMS:
            name = f"{quantity} {POINT_ITEMS[number]}"
            points[name] = (POINT_ITEMS[number], quantity)
            return name
        return item_name(number)

    chest_rows = []
    used_names: Counter[str] = Counter()
    for chest, chapter, maps_needed, keys in [*sorted(chests, key=lambda row: row[0].number),
                                              *sorted(behind_captains, key=lambda row: row[0].number)]:
        number, quantity = chest.content
        content = content_name(number, quantity)
        place = rom.map_names.get(chest.maps[0], chest.maps[0])
        name = f"{place} - {content}"
        used_names[name] += 1
        if used_names[name] > 1:
            name = f"{name} ({used_names[name]})"
        chest_rows.append((name, chest.number, chest.maps[0], chapter, (content, 1 if number in POINT_ITEMS else quantity),
                           tuple(item_name(k) for k in keys), maps_needed,
                           tuple(sorted(captains[chest.maps[0]].region_maps)) if chest.maps[0] in captains else None))

    match_rows = []
    seen_matches: set[int] = set()
    team_count: Counter[str] = Counter()
    for scene in story.scenes:
        for match in scene.matches:
            if match not in STORY_MATCHES or match in seen_matches or not scene.steps or not 1 <= scene.chapter <= LAST_CHAPTER:
                continue
            seen_matches.add(match)
            team = story.opponents.get(match, "?")
            team_count[team] += 1
            name = f"{team} Match" + (f" ({team_count[team]})" if team_count[team] > 1 else "")
            match_rows.append((name, match, scene.chapter, max(scene.steps)))
    # Les autres : l'étape est réglée par une scène que celle du match appelle (C80). Une équipe déjà présente dans le
    # chapitre, c'est l'autre mi-temps du même match ; la finale, c'est l'objectif.
    by_number = {scene.number: scene for scene in story.scenes}
    for scene in story.scenes:
        for match in scene.matches:
            if match not in STORY_MATCHES or match in seen_matches or not 1 <= scene.chapter <= LAST_CHAPTER:
                continue
            step = step_after(scene, by_number)
            team = story.opponents.get(match, "?")
            if step is None or step > LAST_CHAPTER * 10_000 + 9_999 or (team, scene.chapter) in {
                    (story.opponents.get(row[1], "?"), row[2]) for row in match_rows}:
                continue
            seen_matches.add(match)
            team_count[team] += 1
            name = f"{team} Match" + (f" ({team_count[team]})" if team_count[team] > 1 else "")
            match_rows.append((name, match, scene.chapter, step))
    match_rows.sort(key=lambda row: row[3])

    lines = [
        '"""Game data of the world, generated by research/scripts/build_world_data.py from the ROM: do not edit by hand.',
        "",
        "Item and place names are the official English names of the European release (Team Ogre Attacks!).",
        '"""',
        "from typing import NamedTuple",
        "",
        "",
        "class ChestData(NamedTuple):",
        "    name: str",
        "    number: int",
        '    """Chest number: its bit in the opened-chest table (research/ram_map.md)."""',
        "    map: str",
        "    chapter: int",
        '    """Story chapter from which the chest can be reached (an estimate from the game scripts, research C19, C23)."""',
        "    contents: tuple[str, int]",
        '    """Original contents (item name, quantity), put in the item pool."""',
        "    keys: tuple[str, ...]",
        '    """Keys needed by the locked door on the way (all of them)."""',
        "    region_maps: tuple[str, ...]",
        '    """Region maps that open the chest\'s region on the Japan map (any of them); empty if the story opens it."""',
        "    captain_maps: tuple[str, ...] | None = None",
        '    """For a chest that only opens once a captain is beaten (option captain_chests): the region maps needed to reach',
        '    him, all of them; the releases differ, so these are the needs of all three (research C106)."""',
        "",
        "",
        "class GiftData(NamedTuple):",
        "    name: str",
        "    number: int",
        '    """Item number of the gift, plus 1000 for a later gift of the same item."""',
        "    items: tuple[int, ...]",
        '    """The item the scene gives, or the items the player chooses one of."""',
        "    chapter: int",
        "    story_step: int",
        '    """The location is done once the story step reaches this value (read in the game scripts)."""',
        "    shuffled: bool",
        '    """The item goes to the item pool and the client takes the gift back; a quest item stays with the player."""',
        "",
        "",
        "class ShopData(NamedTuple):",
        "    number: int",
        '    """Line of the shop in shop.dat."""',
        "    map: str",
        '    """The room of its counter."""',
        "    name: str",
        "    chapter: int",
        "    region_maps: tuple[str, ...]",
        "    goods: tuple[tuple[int, int, str], ...]",
        '    """(item number, price in Prestige Points, name), cheapest first."""',
        "",
        "",
        "class MatchData(NamedTuple):",
        "    name: str",
        "    number: int",
        '    """Entry of the game\'s match table (games.dat)."""',
        "    chapter: int",
        "    story_step: int",
        '    """The location is done once the story step reaches this value (read in the game scripts)."""',
        "",
        "",
        "ITEMS: dict[str, tuple[int, str]] = {",
        "    # name: (item number, which is also its slot in the inventory, kind)",
        *[f"    {name!r}: ({number}, {kind!r})," for name, (number, kind) in item_rows.items()],
        "}",
        "",
        "POINTS: dict[str, tuple[str, int]] = {",
        *[f"    {name!r}: ({kind!r}, {amount})," for name, (kind, amount) in sorted(points.items(),
                                                                                 key=lambda p: (p[1][0], p[1][1]))],
        "}",
        "",
        "CHESTS: tuple[ChestData, ...] = (",
        *[f"    ChestData({name!r}, {number}, {code!r}, {chapter}, {contents!r}, {keys!r}, {maps!r}"
          + (f", {captain_maps!r})," if captain_maps is not None else "),")
          for name, number, code, chapter, contents, keys, maps, captain_maps in chest_rows],
        ")",
        "",
        "CHEST_POSITIONS: dict[int, tuple[float, float]] = {",
        "    # chest number: (x, z) on its map",
        *[f"    {number}: {position!r}," for number, position in chest_places(rom, {row[1]: row[2] for row in chest_rows})],
        "}",
        "",
        "STORY_GIFTS: tuple[GiftData, ...] = (",
        *[f"    GiftData({name!r}, {number}, {numbers!r}, {chapter}, {step}, {shuffled}),"
          for name, number, numbers, chapter, step, shuffled in gifts],
        ")",
        "",
        "SHOPS: tuple[ShopData, ...] = (",
        *[line for number, room, title, chapter, maps, goods in shop_rows(rom, region_maps)
          for line in (f"    ShopData({number}, {room!r}, {title!r}, {chapter}, {maps!r}, (",
                       *[f"        ({item}, {price}, {name!r})," for item, price, name in goods], "    )),")],
        ")",
        "",
        "STORY_MATCHES: tuple[MatchData, ...] = (",
        *[f"    MatchData({name!r}, {number}, {chapter}, {step})," for name, number, chapter, step in match_rows],
        ")",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str]) -> None:
    with Game() as game:
        rom = Rom(game)
        content = build(rom, Story(rom), all_releases(rom))
    if argv[:1] == ["--check"]:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit(f"{OUTPUT} n'est pas à jour : relancer build_world_data.py")
        print("à jour")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(content, encoding="utf-8")
        print(f"écrit {OUTPUT} ({content.count(chr(10))} lignes)")


if __name__ == "__main__":
    main(sys.argv[1:])
