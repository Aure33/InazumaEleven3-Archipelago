"""Génère research/rom_names.md à partir du jeu 3DS *Team Ogre Attacks!* (D10, #4) : noms officiels anglais et
français (D12) des objets, techniques, équipes et boutiques, contenu des coffres, débuts de chapitre.

    research/.venv/bin/python research/scripts/extract_rom_data.py          # écrit research/rom_names.md
    research/.venv/bin/python research/scripts/extract_rom_data.py --check  # vérifie qu'il est à jour

Le fichier généré ne contient que des noms et des nombres, jamais d'octets de la ROM ; il ne se modifie pas à la main
(IE1 D19). Repris d'`extract_rom_data.py` d'IE2, avec les formats revus sur la 3DS (C7–C9). Le placement des coffres,
les cartes, les clés et les matchs viendront avec #5, #6, #7 et #8.
"""
from __future__ import annotations

import itertools
import re
import struct
import sys
import zlib
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from level5 import unscramble
from rom3ds import Game
from rom_text import decode
from ssd import Instruction, parse, read_crc_pack, text_records

REPO = Path(__file__).resolve().parents[2]
OUTPUT = REPO / "research" / "rom_names.md"
PRODUCT_CODE = "CTR-P-AXGP"
LANGS = ("en", "fr")

ITEM_SIZE = 44  # item.dat : fiches brouillées (level5.unscramble), C8
ITEM_NAME = 29  # nom sur 29 octets (avec l'octet nul), puis la catégorie
ITEM_CATEGORY = 29
ITEM_TECHNIQUE = 30  # u16 : technique apprise par un manuel (catégorie 0x0F), hypothèse
ITEM_PRICE = 32  # u16 : prix (Milk 10, clés 6 000, comme IE2), hypothèse
RESERVED_NAME = "システム予約"  # « réservé au système » : cases vides
COMMAND_SIZE = 36  # command.dat : u16 à l'octet 24 = case du nom dans command.STR
COMMAND_NAME = 24
COMMAND_TEXT_SLOT = 32
TEAM_SIZE = 352  # team.pkb : nom sur 32 octets ; team.pkh : « PackNum », u32 n° des équipes dès 0x30
TEAM_IDS = 0x30
TREASURE_HEADER = 16
TREASURE_SIZE = 16  # 4 × (u16 objet, u16 quantité) ; le coffre n° n lit la case n − 1 (IE1 C6)
TREASURE_PAIRS = 4
IZ_TYPE = 0  # INAZUMA.INI de The Ogre : paire lue à l'ouverture d'un coffre (IE2 C16, à revérifier sur la 3DS)
SHOP_LIST = 35  # shop.dat : 35 u16 par boutique, et non 32 comme IE2 (C98) (n° = ligne de ShopName.dat)

MAP_CODE = re.compile(r"mr\d\d[a-z]\d\d")
MAP_OBJECT_HEADER = 16
MAP_OBJECT_SIZE = 56
MAP_OBJECT_CHEST = 3  # octet 1 d'une fiche de mrobj ; octet 0 = n° dans la carte ; u32 n° de coffre à +0x28 (IE2)
OP_FUNCTION = 0x3001  # (n°, étiquette, paramètres…) : début de fonction ; l'appel a l'étiquette pour opcode
OP_BOX = 0x4020
OP_LINK = 0x4021  # coffre : (4, n° dans la carte, 0, 1) ; porte : 24 arguments, carte d'arrivée en texte
CHEST_LINK = 4
ZONE_LINK = 1  # 0x4021 (1, n°, …) : zone n°, dans la boîte 0x4020 qui précède
OP_EXIT = 0x4027  # sortie de carte : carte d'arrivée = texte de l'instruction
DOOR_ARGS = 24
DOOR_KEY = 22  # argument de la clé exigée par une porte (IE2, à revérifier : #6)
OP_MINIMAP = 0x4037  # (…, texte « mrXXyYY_mn », texte du nom du lieu, …) dans les scripts d'initialisation
DEAD_LINKS = {("mr02b09", "mr02b07")}
"""Passages hors d'atteinte : la sortie de la galerie marchande vers la gare d'Inazuma est posée à 18 unités du bout du
couloir, hors de la carte ; le couloir mène à la carte générale (C96)."""
NOT_RIGHT_NOW = 35_140_267
"""Script où Mark dit « Not right now… » et recule : l'entrée est fermée (C95)."""
OP_HERE = 0x401D  # n° de la zone où est Mark
STORY_STEP = 65541
OP_EQUAL, OP_LESS = 0x7003, 0x7005  # (a, b) : a == b, a < b
CHAPTERS = 10  # « You completed chapter 10! » est le dernier jalon ; le chapitre 11 n'a qu'une scène
PROLOGUE = 0
AFTER_ENDING = 11
"""« Chapitre » des cartes marquées クリア後 (après la fin) dans SCRIPTINFOMAP.TXT, et du chapitre 11."""
CHAPTER_START = 31  # eve31CC0000 : début du chapitre CC (EVENTINFO.TXT) ; 31120000 = prologue
STORY_SCENE = 32  # eve32CCxxxx : scène du chapitre CC ; 3250xxxx / 3251xxxx : scènes propres à The Ogre
PROLOGUE_START = 12
OP_GIVE = (0x404B, 0x404C)
OP_COUNT = 0x409D
OP_REMOVE = 0x40A5
OP_FLAGS = 0x4054  # (1, k, k) : ouvre la région k (comme IE2 C26) ; (p, p, x) : ouvre le point p (C87)
OP_TEAM = 0x40BE  # (n, 2, 0|1, 0) : change une équipe d'un parcours de compétition (C21, hypothèse)
OP_NOT_LESS = 0x7006  # (a, b) : a ≤ b
STORY_STEP = 65541  # variable : étape de l'histoire (chapitre × 10 000 + étape), comme IE2
EXCHANGES = range(35500001, 35500100)
"""Scripts lancés quand on « utilise » un objet du sac (cartes de région, tickets…), un par objet (C20)."""
WORLD_MAP_FLAG = 1
WORLD_MAP_SCRIPT = 35010100  # carte générale : un cas (0x600D) par point, 0x4019 = carte d'arrivée (texte), C22
OP_CASE = 0x600D
OP_WARP = 0x4019
OP_DEBUG_TEXT = 0x3070
DEBUG_MARK = b"dbg_"  # « ■dbg_地図開示 » : fonction de débogage (révèle toute la carte), à ignorer
REGION_SPOTS = 21  # point p de la carte générale → région (p − 1) // 21 (C22)
LIOCOTT_FLAG_BASE = 200  # drapeau d'ouverture : n° de région (Japon 1–10), 200 + n° (Liocott 11–23), hypothèse C22
LIOCOTT_FLAGS = range(LIOCOTT_FLAG_BASE + 11, LIOCOTT_FLAG_BASE + 24)
VARIABLE = 5  # type d'un argument lu dans une variable ou un paramètre de fonction

CATEGORIES = {
    0x00: "points", 0x01: "boisson", 0x02: "barre", 0x03: "nourriture", 0x09: "objet de l'histoire",
    0x0C: "objet clé", 0x0E: "formation offensive", 0x0F: "manuel", 0x11: "formation défensive",
    0x12: "manuel (?)", 0x15: "maillot", 0x16: "crampons", 0x17: "gants", 0x18: "bracelet", 0x19: "pendentif",
}
"""Catégories (octet 29 d'item.dat), nommées d'après les objets qu'elles contiennent (IE2 pour les communes)."""


# --- Lecture des tables (fonctions pures, testées sans ROM) ------------------------------------------------------


@dataclass(frozen=True)
class Item:
    id: int
    category: int
    technique: int
    price: int
    name: str


def text(raw: bytes) -> str:
    """Texte d'un champ (ASCII, accents d'un octet, Shift-JIS), sans retours à la ligne."""
    return decode(raw, accents=True).replace("\r", "").replace("\n", " ").strip()


def read_items(data: bytes) -> dict[int, Item]:
    """N° → objet, pour les fiches qui ont un nom (n° 0 et « システム予約 » exclus)."""
    items = {}
    for i in range(1, len(data) // ITEM_SIZE):
        record = unscramble(data[i * ITEM_SIZE:(i + 1) * ITEM_SIZE])
        name = text(record[:ITEM_NAME])
        if name and name != RESERVED_NAME:
            technique, price = struct.unpack_from("<HH", record, ITEM_TECHNIQUE)
            items[i] = Item(i, record[ITEM_CATEGORY], technique, price, name)
    return items


def read_command_names(data: bytes, strings: bytes) -> dict[int, str]:
    """N° de fiche de command.dat (technique) → nom."""
    names = {}
    for k in range(len(data) // COMMAND_SIZE):
        slot = struct.unpack_from("<H", data, k * COMMAND_SIZE + COMMAND_NAME)[0]
        name = text(strings[slot * COMMAND_TEXT_SLOT:(slot + 1) * COMMAND_TEXT_SLOT]) if slot else ""
        if name:
            names[k] = name
    return names


def read_teams(pkh: bytes, pkb: bytes) -> dict[int, str]:
    count = len(pkb) // TEAM_SIZE
    ids = struct.unpack_from(f"<{count}I", pkh, TEAM_IDS)
    teams = {}
    for k, team_id in enumerate(ids):
        name = text(pkb[k * TEAM_SIZE:k * TEAM_SIZE + 32])
        if name:
            teams[team_id] = name
    return teams


def read_treasure(data: bytes) -> dict[int, list[tuple[int, int]]]:
    """N° de coffre → ses 4 paires (objet, quantité), pour les cases dont au moins une paire a un objet."""
    count = struct.unpack_from("<I", data, 0)[0]
    chests = {}
    for i in range(count):
        words = struct.unpack_from(f"<{2 * TREASURE_PAIRS}H", data, TREASURE_HEADER + i * TREASURE_SIZE)
        pairs = [(words[k], words[k + 1]) for k in range(0, 2 * TREASURE_PAIRS, 2)]
        if any(item for item, _ in pairs):
            chests[i + 1] = pairs
    return chests


def chest_content(pairs: list[tuple[int, int]]) -> tuple[int, int] | None:
    """Objet donné par un coffre (règle d'IE2 C16) : la paire n° IZ_TYPE, sinon la paire 0 ; quantité 0 = 1."""
    item, quantity = pairs[IZ_TYPE]
    if not item:
        item, quantity = pairs[0]
    return (item, quantity or 1) if item else None


def read_shops(data: bytes) -> dict[int, list[int]]:
    """N° de boutique → objets vendus (listes de shop.dat, dans l'ordre des lignes de ShopName.dat)."""
    shops = {}
    for number in range(len(data) // (2 * SHOP_LIST)):
        items = [v for v in struct.unpack_from(f"<{SHOP_LIST}H", data, number * 2 * SHOP_LIST) if v]
        if items:
            shops[number] = items
    return shops


def read_lines(data: bytes) -> list[str]:
    return [text(line) for line in data.split(b"\r\n")]


def read_chapter_starts(data: bytes) -> list[tuple[int, str]]:
    """EVENTINFO.TXT : (n° du script de début, libellé japonais) ; la partie « デバッグ » est ignorée."""
    out = []
    for line in data.decode("cp932").splitlines():
        if "デバッグ" in line:
            break
        if line.startswith("eve") and "," in line:
            script, label = line.split(",", 1)
            out.append((int(script[3:11]), label))
    return out


def map_codes(*texts: str) -> set[str]:
    return {code for text in texts for code in MAP_CODE.findall(text)}


def scene_chapters(script_list: str) -> dict[int, int]:
    """N° de scène de l'histoire → chapitre, d'après l'ordre de DEBUG_SCRIPT_LIST.txt (partie « -event- »).

    Les scènes 32CCxxxx sont au chapitre CC (3212xxxx : « prologue », étapes 120xxx). Les autres (3250xxxx, 3251xxxx :
    The Ogre) prennent le chapitre de la scène 32CC qui les précède dans la liste, et le chapitre 1 si elles sont
    avant la première : elles règlent les étapes 10xxx (C25)."""
    chapters: dict[int, int] = {}
    current = 1
    events = script_list.split("-event-", 1)[-1]
    for line in events.splitlines():
        line = line.strip()
        if not line.isdigit():
            continue
        number = int(line)
        prefix, chapter = divmod(number // 10000, 100)
        if prefix == STORY_SCENE and chapter == PROLOGUE_START:
            chapters[number] = PROLOGUE
            continue
        if prefix == STORY_SCENE and 1 <= chapter <= AFTER_ENDING:
            current = chapter
        chapters[number] = current
    return chapters


def numbered_chapter(script: int) -> int | None:
    """Chapitre d'une scène 32CCxxxx d'après son numéro (pour celles absentes de DEBUG_SCRIPT_LIST.txt)."""
    prefix, chapter = divmod(script // 10000, 100)
    if prefix == STORY_SCENE and chapter == PROLOGUE_START:
        return PROLOGUE
    return chapter if prefix == STORY_SCENE and 1 <= chapter <= AFTER_ENDING else None


def chapter_start(script: int) -> int | None:
    """Chapitre d'un script de début de chapitre 31CC0000 (31120000 = prologue)."""
    prefix, chapter = divmod(script // 10000, 100)
    if prefix != CHAPTER_START or script % 10000:
        return None
    if chapter == PROLOGUE_START:
        return PROLOGUE
    return chapter if 1 <= chapter <= AFTER_ENDING else None


def mentioned_maps(code_texts: dict[int, list[tuple[int, bytes]]], *more: dict[int, list[tuple[int, bytes]]]) -> set[str]:
    """Cartes citées par leur code exact (« mr07b03 ») dans les textes d'un script."""
    found = set()
    for texts in (code_texts, *more):
        for entries in texts.values():
            for _, raw in entries:
                text = raw.decode("latin-1")
                if MAP_CODE.fullmatch(text):
                    found.add(text)
    return found


def region(code: str) -> str:
    return code[:4]


@dataclass(frozen=True)
class Mention:
    chapter: int
    chapter_script: bool
    maps: frozenset[str]


MIXED_REGIONS = {"mr88"}
"""Groupes de cartes qui mélangent des lieux sans rapport (mr88 : le futur du prologue, le manoir de Zoolan, des
salles de Liocott) : pas de chapitre de région pour eux."""
SEEN_IN_GAME = {"mr88b41": 1}
"""Cartes vues en jeu à un chapitre donné (C13, C25 : mr88b41 « Future - Street » au début, étape 10040 = chapitre 1)."""


def date_maps(maps: Iterable[str], mentions: Iterable[Mention], after_ending: set[str]) -> dict[str, tuple[int, str]]:
    """Carte → (chapitre où elle devient accessible, source), **hypothèse** (méthode d'IE2 C17, revue pour IE3).

    Sources : « vu en jeu » (SEEN_IN_GAME) ; « après la fin » (SCRIPTINFOMAP.TXT) ; « cité » = la 1re scène de
    l'histoire qui cite la carte, mais pas avant le chapitre de sa région ; « région » = carte jamais citée, chapitre
    où les cartes de son groupe mrXX sont le plus citées. Les citations par les scripts de début de chapitre comptent
    seulement si la carte n'est pas citée par tous (code commun)."""
    mentions = list(mentions)
    starts = {m.chapter for m in mentions if m.chapter_script}
    per_region: dict[str, Counter[int]] = {}
    seen: dict[str, set[int]] = {}
    in_chapter_scripts: dict[str, set[int]] = {}
    for mention in mentions:
        if mention.chapter_script:
            for code in mention.maps:
                in_chapter_scripts.setdefault(code, set()).add(mention.chapter)
            continue
        for name in {region(code) for code in mention.maps} - MIXED_REGIONS:
            per_region.setdefault(name, Counter())[mention.chapter] += 1
        for code in mention.maps:
            seen.setdefault(code, set()).add(mention.chapter)
    for code, chapters in in_chapter_scripts.items():
        if len(chapters) < len(starts):
            seen.setdefault(code, set()).update(chapters)
    region_chapter = {name: min(c, key=lambda k: (-c[k], k)) for name, c in per_region.items()}
    dated: dict[str, tuple[int, str]] = {}
    for code in sorted(maps):
        if code in SEEN_IN_GAME:
            dated[code] = (SEEN_IN_GAME[code], "vu en jeu")
        elif code in after_ending:
            dated[code] = (AFTER_ENDING, "après la fin")
        elif code in seen:
            dated[code] = (max(min(seen[code]), region_chapter.get(region(code), PROLOGUE)), "cité")
        elif region(code) in region_chapter:
            dated[code] = (region_chapter[region(code)], "région")
    return dated


def spread_dates(dated: dict[str, tuple[int, str]], links: dict[str, list[tuple[str, int]]]) -> dict[str, tuple[int, str]]:
    """Cartes encore sans date : le plus tard des cartes datées qui y mènent sans clé (prudent, IE2 D17), de proche en
    proche (source « voisin »). Les cartes déjà datées ne changent pas."""
    out = dict(dated)
    changed = True
    while changed:
        changed = False
        for place, targets in sorted(links.items()):
            if place not in out:
                continue
            for target, key in targets:
                if key or target in dated:
                    continue
                if target not in out or out[place][0] > out[target][0]:
                    out[target] = (out[place][0], "voisin")
                    changed = True
    return out


def reachable(start: str, links: dict[str, list[tuple[str, int]]], avoid: Iterable[str] = ()) -> set[str]:
    """Cartes atteintes depuis start par les sorties et portes sans clé, sans passer par avoid."""
    skip, seen, todo = set(avoid), {start}, [start]
    while todo:
        current = todo.pop()
        for target, key in links.get(current, ()):
            if not key and target not in seen | skip:
                seen.add(target)
                todo.append(target)
    return seen


def closed_zones(code: list[Instruction]) -> dict[int, int]:
    """Zone → étape de l'histoire où elle s'ouvre : fonctions d'un script de chapitre qui lancent NOT_RIGHT_NOW tant que
    l'étape est plus petite (C95)."""
    out: dict[int, int] = {}
    function: list[Instruction] = []
    for ins in [*code, Instruction(-1, OP_FUNCTION, (), ())]:
        if ins.opcode != OP_FUNCTION:
            function.append(ins)
            continue
        if any(NOT_RIGHT_NOW in i.args for i in function):
            here = {i.number for i in function if i.opcode == OP_HERE}
            until = [i.args[1] for i in function if i.opcode == OP_LESS and i.args[0] == STORY_STEP]
            for i in function:
                if i.opcode == OP_EQUAL and i.args[0] in here and until:
                    out[i.args[1]] = max(until)
        function = []
    return out


def closed_exits(code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]], zones: dict[int, int],
                 ) -> dict[str, int]:
    """Carte d'arrivée → étape où s'ouvre le premier de ses passages, si tous sont dans une zone fermée."""
    found: list[tuple[str, float, float]] = []
    boxes: list[tuple[int, tuple[int, ...]]] = []
    box: tuple[int, ...] = ()
    for ins in code:
        if ins.opcode == OP_BOX:
            box = ins.args
        target = next((t for t in (raw.decode("latin-1") for _, raw in texts.get(ins.number, [])) if MAP_CODE.fullmatch(t)),
                      None)
        if ins.opcode == OP_EXIT and target:
            found.append((target, ins.args[0], ins.args[2]))
        elif ins.opcode == OP_LINK and box:
            if target and len(ins.args) == DOOR_ARGS:
                found.append((target, box[1], box[3]))
            elif ins.args[0] == ZONE_LINK and ins.args[1] in zones:
                boxes.append((zones[ins.args[1]], box))
    steps: dict[str, list[int]] = {}
    for target, x, z in found:
        steps.setdefault(target, []).append(max(
            (step for step, b in boxes if abs(x - b[1]) <= b[4] and abs(z - b[3]) <= b[6]), default=0))
    return {target: min(values) for target, values in steps.items() if min(values)}


def reach_chapters(start: str, chapter: int, links: dict[str, list[tuple[str, int]]],
                   closed: dict[tuple[str, str], int]) -> dict[str, int]:
    """Carte → chapitre où on l'atteint depuis start (ouvert au chapitre donné), par les passages sans clé ; un passage
    fermé attend son chapitre."""
    out = {start: chapter}
    todo = [start]
    while todo:
        place = todo.pop()
        for target, key in links.get(place, ()):
            when = max(out[place], closed.get((place, target), 0))
            if not key and when < out.get(target, AFTER_ENDING + 1):
                out[target] = when
                todo.append(target)
    return out


def after_ending_maps(script_info_map: str) -> set[str]:
    """Cartes marquées « クリア後 » (après la fin) dans SCRIPTINFOMAP.TXT."""
    return {line[:7] for line in script_info_map.splitlines() if "クリア後" in line and MAP_CODE.fullmatch(line[:7])}


def chest_links(code: list[Instruction]) -> list[Instruction]:
    """Lien 0x4021 (4, n° dans la carte, 0, x) qui suit la boîte 0x4020 de chaque coffre d'un script de carte."""
    return [link for box, link in itertools.pairwise(code)
            if box.opcode == OP_BOX and link.opcode == OP_LINK and link.args and link.args[0] == CHEST_LINK]


def read_map_objects(data: bytes) -> dict[int, int]:
    """Fiches de coffre d'une carte (paquet mrobj) : n° dans la carte → n° de coffre."""
    chests = {}
    for k in range(struct.unpack_from("<I", data, 0)[0]):
        base = MAP_OBJECT_HEADER + k * MAP_OBJECT_SIZE
        if base + MAP_OBJECT_SIZE <= len(data) and data[base + 1] == MAP_OBJECT_CHEST:
            chests[data[base]] = struct.unpack_from("<I", data, base + 0x28)[0]
    return chests


def map_links(code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> list[tuple[str, int]]:
    """(carte d'arrivée, clé exigée ou 0) des sorties (0x4027) et des portes (0x4021 à 24 arguments) d'une carte."""
    links = []
    for ins in code:
        targets = [raw.decode("latin-1") for _, raw in texts.get(ins.number, [])]
        target = next((t for t in targets if MAP_CODE.fullmatch(t)), None)
        if target is None:
            continue
        if ins.opcode == OP_EXIT:
            links.append((target, 0))
        elif ins.opcode == OP_LINK and len(ins.args) == DOOR_ARGS:
            links.append((target, ins.args[DOOR_KEY]))
    return links


def minimap_names(code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> dict[str, str]:
    """Code de carte → nom du lieu, d'après 0x4037 (texte « mrXXyYY_mn », puis le texte du nom)."""
    names = {}
    for ins in code:
        if ins.opcode != OP_MINIMAP:
            continue
        found = [raw for _, raw in sorted(texts.get(ins.number, []))]
        for first, second in itertools.pairwise(found):
            file_name = first.decode("latin-1")
            if file_name.endswith("_mn") and MAP_CODE.fullmatch(file_name[:-3]):
                names.setdefault(file_name[:7], text(second))
    return names


def item_operations(code: list[Instruction]) -> list[tuple[str, int]]:
    """(donne / compte / retire, n° d'objet) des commandes d'inventaire à objet constant d'un script."""
    names = {OP_COUNT: "compte", OP_REMOVE: "retire"} | dict.fromkeys(OP_GIVE, "donne")
    return [(names[ins.opcode], ins.args[0]) for ins in code
            if ins.opcode in names and ins.args and ins.types and ins.types[0] == 1]


def function_bodies(code: list[Instruction]) -> list[list[Instruction]]:
    """Le code découpé en fonctions (chaque 0x3001 en ouvre une)."""
    bodies: list[list[Instruction]] = [[]]
    for ins in code:
        if ins.opcode == OP_FUNCTION and bodies[-1]:
            bodies.append([])
        bodies[-1].append(ins)
    return bodies


def is_debug(body: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> bool:
    return any(DEBUG_MARK in raw for ins in body if ins.opcode == OP_DEBUG_TEXT for _, raw in texts.get(ins.number, []))


def opened_flags(code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> set[int]:
    """Drapeaux posés par 0x4054 (1, k, k) à k constant, hors fonctions de débogage."""
    return {ins.args[1] for body in function_bodies(code) if not is_debug(body, texts) for ins in body
            if ins.opcode == OP_FLAGS and len(ins.args) == 3 and ins.args[0] == WORLD_MAP_FLAG
            and ins.args[1] == ins.args[2] and ins.types[1] == 1}


def spot_events(code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> list[tuple[int, bool]]:
    """(point ou drapeau de la carte générale, True ouvert / False fermé), dans l'ordre du script (C87).

    Un point p s'ouvre par `0x4054 (p, p, x)`, le plus souvent dans une petite fonction à paramètre du script, appelée par
    un opcode égal à son étiquette (`0x20xx (p)`). `0x4054 (1, k, k)` ouvre la région k, `(-1, k, k)` ferme le point ou
    la région k. Un drapeau de région est rendu en négatif."""
    openers: set[int] = set()
    for body in function_bodies(code):
        head = body[0]
        if head.opcode == OP_FUNCTION and len(head.args) == 3 and any(
                ins.opcode == OP_FLAGS and len(ins.args) == 3 and ins.args[:2] == (head.args[2],) * 2
                and ins.types[0] == VARIABLE for ins in body):
            openers.add(head.args[1])
    out = []
    for body in function_bodies(code):
        if is_debug(body, texts):
            continue
        for ins in body:
            if ins.opcode in openers and ins.args and ins.types[0] == 1:
                out.append((ins.args[0], True))
            elif ins.opcode == OP_FLAGS and len(ins.args) == 3 and ins.types[0] == 1:
                first, number, last = ins.args
                if first == WORLD_MAP_FLAG and number == last and ins.types[1] == 1:
                    out.append((-number, True))
                elif first == -1 and number == last:
                    out.append((-number if number < 21 or number in LIOCOTT_FLAGS else number, False))
                elif first == number and first > 1:
                    out.append((first, True))
    return out


def lasting_chapter(events: Iterable[tuple[int, bool]]) -> int | None:
    """Chapitre à partir duquel c'est ouvert pour de bon : une fermeture suivie d'une réouverture dans un chapitre
    d'après repousse la date (zone anglaise de Liocott : ch. 6, fermée, puis ch. 8)."""
    start: int | None = None
    closed_in: int | None = None
    for chapter, opened in events:
        if not opened:
            closed_in = chapter
        elif start is None or (closed_in is not None and chapter > closed_in):
            start, closed_in = chapter, None
        else:
            closed_in = None
    return None if closed_in is not None else start


def world_map_spots(code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> dict[int, list[str]]:
    """Point de la carte générale → cartes d'arrivée (0x4019 après le cas 0x600D du point)."""
    spots: dict[int, list[str]] = {}
    current: tuple[int, ...] = ()
    for ins in code:
        if ins.opcode == OP_CASE:
            current = ins.args[1:]
        elif ins.opcode == OP_WARP and len(current) == 1:
            for _, raw in texts.get(ins.number, []):
                code_text = raw.decode("latin-1")
                if MAP_CODE.fullmatch(code_text) and code_text not in spots.setdefault(current[0], []):
                    spots[current[0]].append(code_text)
    return spots


def spot_region(spot: int) -> int:
    return (spot - 1) // REGION_SPOTS


def region_flag(region_number: int) -> int:
    return region_number if region_number <= 10 else LIOCOTT_FLAG_BASE + region_number


@dataclass(frozen=True)
class Exchange:
    """Ce que fait un objet « utilisé » depuis le sac (script 3550xxxx, C20)."""
    script: int
    item: int
    regions: tuple[int, ...]
    teams: tuple[int, ...]
    min_step: int | None
    message: str


def read_exchange(number: int, code: list[Instruction], messages: list[str]) -> Exchange | None:
    removed = [item for kind, item in item_operations(code) if kind == "retire"]
    if not removed:
        return None
    regions = tuple(ins.args[1] for ins in code if ins.opcode == OP_FLAGS and len(ins.args) == 3
                    and ins.args[0] == WORLD_MAP_FLAG and ins.args[1] == ins.args[2])
    teams = tuple(sorted({ins.args[0] for ins in code if ins.opcode == OP_TEAM and ins.args}))
    steps = [ins.args[0] for ins in code if ins.opcode == OP_NOT_LESS and len(ins.args) == 2 and ins.args[1] == STORY_STEP]
    return Exchange(number, removed[0], regions, teams, min(steps) if steps else None, messages[0] if messages else "")


@dataclass(frozen=True)
class Chest:
    number: int
    content: tuple[int, int] | None
    maps: list[str]
    chapter: int | None


# --- La ROM -----------------------------------------------------------------------------------------------------


@dataclass
class Rom:
    game: Game

    def get(self, path: str, lang: str | None = None) -> bytes:
        return self.game.get(path, lang)

    @cached_property
    def items(self) -> dict[str, dict[int, Item]]:
        return {lang: read_items(self.get("logic/item.dat", lang)) for lang in LANGS}

    @cached_property
    def techniques(self) -> dict[str, dict[int, str]]:
        return {lang: read_command_names(self.get("logic/command.dat", lang), self.get("logic/command.STR", lang))
                for lang in LANGS}

    @cached_property
    def teams(self) -> dict[str, dict[int, str]]:
        return {lang: read_teams(self.get("logic/team.pkh", lang), self.get("logic/team.pkb", lang)) for lang in LANGS}

    @cached_property
    def shop_names(self) -> dict[str, list[str]]:
        return {lang: read_lines(self.get("logic/ShopName.dat", lang)) for lang in LANGS}

    @cached_property
    def shops(self) -> dict[int, list[int]]:
        return read_shops(self.get("logic/shop.dat", "en"))

    @cached_property
    def treasure(self) -> dict[int, list[tuple[int, int]]]:
        return read_treasure(self.get("script/treasurebox.dat"))

    @cached_property
    def chapters(self) -> list[tuple[int, str]]:
        return read_chapter_starts(self.get("EVENTINFO.TXT"))

    @cached_property
    def map_list(self) -> list[str]:
        """Codes de carte de SCRIPTINFOMAP.TXT et DEBUG_MAPJUMP_LIST.TXT (noms des fichiers des paquets mr, mrobj)."""
        return sorted(map_codes(self.get("SCRIPTINFOMAP.TXT").decode("cp932"),
                                self.get("DEBUG_MAPJUMP_LIST.TXT").decode("cp932")))

    def crc_pack(self, name: str, file_name: str) -> dict[str, bytes]:
        """Paquet mr / mrobj, par code de carte (file_name : « {}.mbld », « {}obj.dat »), C17."""
        entries = read_crc_pack(self.get(f"script/{name}.pkh"), self.get(f"script/{name}.pkb"))
        return {code: entries[key] for code in self.map_list
                if (key := zlib.crc32(file_name.format(code).encode())) in entries}

    @cached_property
    def map_scripts(self) -> dict[str, tuple[list[Instruction], dict[int, list[tuple[int, bytes]]]]]:
        out = {}
        for code, data in self.crc_pack("mr", "{}.mbld").items():
            instructions, end = parse(data)
            out[code] = (instructions, text_records(data, end))
        return out

    @cached_property
    def links(self) -> dict[str, list[tuple[str, int]]]:
        return {code: [(target, key) for target, key in map_links(*script) if (code, target) not in DEAD_LINKS]
                for code, script in self.map_scripts.items()}

    @cached_property
    def eve(self) -> dict[int, bytes]:
        return self.game.pack("eve", "en")

    @cached_property
    def evet(self) -> dict[int, bytes]:
        return self.game.pack("evet", "en")

    @cached_property
    def scenes(self) -> dict[int, int]:
        return scene_chapters(self.get("DEBUG_SCRIPT_LIST.txt").decode("cp932"))

    def script_texts(self, number: int) -> tuple[list[Instruction], dict[int, list[tuple[int, bytes]]]]:
        instructions, end = parse(self.eve[number])
        return instructions, text_records(self.eve[number], end)

    @cached_property
    def map_names(self) -> dict[str, str]:
        names: dict[str, str] = {}
        for number in sorted(self.eve):
            for code, name in minimap_names(*self.script_texts(number)).items():
                names.setdefault(code, name)
        return names

    @cached_property
    def map_chapters(self) -> dict[str, tuple[int, str]]:
        mentions = []
        for number in sorted(self.eve):
            start = chapter_start(number)
            chapter = start if start is not None else self.scenes.get(number)
            if chapter is None:
                continue
            maps = mentioned_maps(self.script_texts(number)[1], text_records(self.evet.get(number, b"")))
            if maps:
                mentions.append(Mention(chapter, start is not None, frozenset(maps)))
        after = after_ending_maps(self.get("SCRIPTINFOMAP.TXT").decode("cp932"))
        dated = date_maps(self.map_scripts, mentions, after)
        for code, graph in self.graph_chapters.items():
            if dated.get(code, (None, ""))[1] not in ("vu en jeu", "après la fin"):
                dated[code] = graph
        dated = spread_dates(dated, self.links)
        # derrière une porte à clé : pas avant la carte où est la porte
        for place, target in [(place, target) for place, links in sorted(self.links.items()) for target, key in links if key]:
            for code in reachable(target, self.links, avoid=[place]) - set(self.graph_chapters) if place in dated else ():
                if code in dated and dated[code][0] < dated[place][0]:
                    dated[code] = (dated[place][0], "porte à clé")
        return dated

    @cached_property
    def exchanges(self) -> dict[int, Exchange]:
        """N° d'objet → ce que fait son utilisation."""
        out = {}
        for number in EXCHANGES:
            if number in self.eve:
                messages = [text(raw) for entries in text_records(self.evet.get(number, b"")).values() for _, raw in entries]
                exchange = read_exchange(number, self.script_texts(number)[0], messages)
                if exchange:
                    out.setdefault(exchange.item, exchange)
        return out

    @cached_property
    def item_scripts(self) -> dict[int, dict[str, list[str]]]:
        """N° d'objet → {donne / compte / retire : scripts (eve n°, ou carte)}."""
        out: dict[int, dict[str, list[str]]] = {}
        sources = [(str(n), parse(data)[0]) for n, data in sorted(self.eve.items())]
        sources += [(code, script[0]) for code, script in sorted(self.map_scripts.items())]
        for where, code in sources:
            for kind, item in item_operations(code):
                places = out.setdefault(item, {}).setdefault(kind, [])
                if where not in places:
                    places.append(where)
        return out

    def item_sources(self, item: int) -> list[str]:
        """D'où vient un objet : coffres (avec leur chapitre), boutiques, scènes qui le donnent."""
        found = [f"coffre {c.number} ({c.maps[0]}, ch. {chapter_label(c.chapter)})"
                 for c in self.chests.values() if c.content and c.content[0] == item]
        found += [f"boutique {n} ({self.shop_names['en'][n]})" for n, items in self.shops.items() if item in items]
        given = self.item_scripts.get(item, {}).get("donne", [])
        found += [f"eve{script}" + (f" (ch. {chapter_label(self.scenes[int(script)])})" if int(script) in self.scenes else "")
                  for script in given if script.isdigit() and not script.startswith("39")]
        return found

    @cached_property
    def world_map(self) -> dict[int, dict[int, list[str]]]:
        """Région → {point → cartes d'arrivée}."""
        out: dict[int, dict[int, list[str]]] = {}
        for spot, maps in world_map_spots(*self.script_texts(WORLD_MAP_SCRIPT)).items():
            out.setdefault(spot_region(spot), {})[spot] = maps
        return out

    @cached_property
    def region_openings(self) -> dict[int, list[tuple[str, int | None]]]:
        """Drapeau → [(ce qui le pose : « eveN » ou nom d'objet, chapitre ou None)]."""
        out: dict[int, list[tuple[str, int | None]]] = {}
        names = {exchange.script: self.items["en"][item].name for item, exchange in self.exchanges.items()}
        for number in sorted(self.eve):
            if str(number).startswith("39"):
                continue
            start = chapter_start(number)
            chapter = start if start is not None else self.scenes.get(number, numbered_chapter(number))
            for flag in opened_flags(*self.script_texts(number)):
                out.setdefault(flag, []).append((names.get(number, f"eve{number}"), chapter))
        return out

    def region_access(self, region_number: int) -> tuple[int | None, str]:
        """(chapitre d'ouverture par l'histoire, ou None ; objets ou scènes qui l'ouvrent sinon)."""
        openers = self.region_openings.get(region_flag(region_number), [])
        story = [chapter for _, chapter in openers if chapter is not None]
        others = [who for who, chapter in openers if chapter is None]
        return (min(story) if story else None), ", ".join(others)

    @cached_property
    def spot_openings(self) -> dict[int, list[tuple[str, int | None, bool]]]:
        """Point (ou -drapeau de région) → [(ce qui l'ouvre ou le ferme, chapitre ou None, ouvert ?)], par n° de script."""
        out: dict[int, list[tuple[str, int | None, bool]]] = {}
        names = {exchange.script: self.items["en"][item].name for item, exchange in self.exchanges.items()}
        for number in sorted(self.eve):
            if str(number).startswith("39"):
                continue
            start = chapter_start(number)
            chapter = start if start is not None else self.scenes.get(number, numbered_chapter(number))
            for spot, opened in spot_events(*self.script_texts(number)):
                entry = (names.get(number, f"eve{number}"), chapter, opened)
                if entry not in out.setdefault(spot, []):
                    out[spot].append(entry)
        return out

    def spot_access(self, spot: int) -> tuple[int | None, str]:
        """(chapitre où l'histoire ouvre ce point pour de bon, ou None ; objets ou capitaines qui l'ouvrent sinon)."""
        def story(key: int) -> int | None:
            return lasting_chapter((chapter, opened) for _, chapter, opened in self.spot_openings.get(key, [])
                                   if chapter is not None)
        chapter = story(spot)
        region_chapter = story(-region_flag(spot_region(spot)))
        if chapter is not None and region_chapter is not None:
            chapter = max(chapter, region_chapter)
        others = [who for who, when, opened in self.spot_openings.get(spot, []) if when is None and opened]
        return chapter, ", ".join(others)

    @cached_property
    def closed_links(self) -> dict[tuple[str, str], int]:
        """(carte, carte d'arrivée) → chapitre où s'ouvre un passage que l'histoire ferme d'abord (C95)."""
        zones: dict[int, int] = {}
        for number in sorted(self.eve):
            if chapter_start(number) is not None:
                zones |= closed_zones(self.script_texts(number)[0])
        return {(code, target): min(step // 10_000, AFTER_ENDING) for code, script in self.map_scripts.items()
                for target, step in closed_exits(*script, zones).items()}

    @cached_property
    def graph_chapters(self) -> dict[str, tuple[int, str]]:
        """Carte → (chapitre, « graphe : point p ») pour les cartes atteintes sans clé depuis un point de la carte générale
        ouvert par l'histoire ; le plus tôt des points qui l'atteignent (C87)."""
        out: dict[str, tuple[int, str]] = {}
        for spots in self.world_map.values():
            for spot, arrivals in spots.items():
                chapter, _ = self.spot_access(spot)
                if chapter is None:
                    continue
                for arrival in arrivals:
                    for code, when in reach_chapters(arrival, chapter, self.links, self.closed_links).items():
                        if code not in out or when < out[code][0]:
                            late = ", passage fermé avant" if when > chapter else ""
                            out[code] = (when, f"graphe : point {spot}{late}")
        return out

    @cached_property
    def region_requirements(self) -> dict[str, str]:
        """Carte → objets ou capitaines (`eve36…`) qui ouvrent un point d'où on l'atteint, si l'histoire n'en ouvre
        aucun ; « , » = l'un d'eux suffit."""
        out: dict[str, list[str]] = {}
        for spots in self.world_map.values():
            for spot, arrivals in spots.items():
                _, others = self.spot_access(spot)
                for who in others.split(", ") if others else ():
                    for arrival in arrivals:
                        for code in reachable(arrival, self.links):
                            if code not in self.graph_chapters and who not in out.setdefault(code, []):
                                out[code].append(who)
        return {code: ", ".join(who) for code, who in out.items()}

    @cached_property
    def doors(self) -> list[tuple[str, str, int, list[int]]]:
        """(carte, carte derrière la porte, clé, coffres atteints derrière sans revenir par la porte)."""
        out = []
        for place, links in sorted(self.links.items()):
            for target, key in links:
                if key:
                    behind = reachable(target, self.links, avoid=[place])
                    out.append((place, target, key, [c.number for c in self.chests.values() if set(c.maps) & behind]))
        return out

    @cached_property
    def chests(self) -> dict[int, Chest]:
        """Coffres posés : fiche mrobj d'une carte reliée à un 0x4021 (4, n°…) de son script (IE2 C18)."""
        placed: dict[int, list[str]] = {}
        for code, data in self.crc_pack("mrobj", "{}obj.dat").items():
            if code not in self.map_scripts:
                continue
            linked = {link.args[1] for link in chest_links(self.map_scripts[code][0])}
            for slot, chest in read_map_objects(data).items():
                if slot in linked:
                    placed.setdefault(chest, []).append(code)
        out = {}
        for number in sorted(placed):
            maps = placed[number]
            dates = [self.map_chapters[m][0] for m in maps if m in self.map_chapters]
            content = chest_content(self.treasure[number]) if number in self.treasure else None
            out[number] = Chest(number, content, maps, min(dates) if dates else None)
        return out


# --- Markdown ---------------------------------------------------------------------------------------------------


def md(value: object) -> str:
    return str(value).replace("|", "\\|")


def table(header: Iterable[str], rows: Iterable[Iterable[object]]) -> list[str]:
    header = list(header)
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(md(cell) for cell in row) + " |" for row in rows]
    return lines


def item_label(rom: Rom, item: int, quantity: int = 1) -> str:
    entry = rom.items["en"].get(item)
    name = entry.name if entry else f"? ({item})"
    return f"{name} × {quantity}" if quantity > 1 else name


def formats_section() -> list[str]:
    rows = [
        ("`/archive_op.fa` (RomFS)", "archive Level-5 `B123` : 628 dossiers, 19 504 fichiers (`level5.read_b123`, C7)"),
        ("`<lang>/inazuma3_ogre/data_iz/logic/item.dat`",
         (f"fiches brouillées de {ITEM_SIZE} octets (`level5.unscramble`, C8), n° = objet ; nom sur {ITEM_NAME} "
         f"octets, catégorie à l'octet {ITEM_CATEGORY}, u16 à {ITEM_TECHNIQUE} = technique d'un manuel (hypothèse), "
         f"u16 à {ITEM_PRICE} = prix (hypothèse)")),
        ("`<lang>/…/logic/command.dat` / `.STR`",
         (f"fiches de {COMMAND_SIZE} octets, u16 à l'octet {COMMAND_NAME} = case du nom dans `command.STR` (cases de "
         f"{COMMAND_TEXT_SLOT} octets)")),
        ("`<lang>/…/logic/team.pkh` / `.pkb`",
         f"en-tête « PackNum », n° des équipes (u32) dès 0x{TEAM_IDS:X} ; fiches de {TEAM_SIZE} octets, nom sur 32"),
        ("`<lang>/…/logic/ShopName.dat` / `shop.dat`",
         f"une ligne par boutique ; {SHOP_LIST} u16 (objets vendus) par boutique"),
        ("`inazuma3_ogre/data_iz/script/treasurebox.dat`",
         (f"u32 nombre de cases, puis cases de {TREASURE_SIZE} octets dès {TREASURE_HEADER} : {TREASURE_PAIRS} paires "
         "(u16 objet, u16 quantité) ; **identique au fichier de la ROM DS japonaise de The Ogre** (C9)")),
        ("`<lang>/…/script/eve`, `evet`, `mch`, `mcht` ; `…/script/mr`, `mrobj`",
         "paquets SSD du DS (`ssd.py`) ; textes non compressés ; `mr.pkh` a une autre forme (à comprendre, #5 / #7)"),
        ("Texte", ("ASCII, accents français sur un octet (minuscules 0xB1–0xCF comme IE1, majuscules 0xD0–0xDF), apostrophe et quelques signes en "
                  "Shift-JIS (0x8166 « ’ »), restes japonais en Shift-JIS")),
    ]
    return ["## Formats", "", *table(["Fichier", "Forme"], rows), ""]


def items_section(rom: Rom) -> list[str]:
    en, fr = rom.items["en"], rom.items["fr"]
    rows = []
    for number, item in en.items():
        category = CATEGORIES.get(item.category, f"0x{item.category:02X}")
        technique = rom.techniques["en"].get(item.technique, "") if item.category == 0x0F else ""
        rows.append((number, category, item.price, item.name, fr[number].name if number in fr else "", technique))
    return ["## Objets", "", f"Source : `item.dat` (en, fr). {len(en)} objets nommés.", "",
            *table(["N°", "Catégorie", "Prix", "Anglais", "Français", "Technique (manuel)"], rows), ""]


def techniques_section(rom: Rom) -> list[str]:
    en, fr = rom.techniques["en"], rom.techniques["fr"]
    rows = [(number, name, fr.get(number, "")) for number, name in en.items()]
    return ["## Techniques", "", f"Source : `command.dat` / `command.STR`. {len(en)} fiches nommées.", "",
            *table(["N°", "Anglais", "Français"], rows), ""]


def teams_section(rom: Rom) -> list[str]:
    en, fr = rom.teams["en"], rom.teams["fr"]
    rows = [(number, name, fr.get(number, "")) for number, name in sorted(en.items())]
    return ["## Équipes", "", f"Source : `team.pkh` / `team.pkb`. {len(en)} équipes nommées.", "",
            *table(["N°", "Anglais", "Français"], rows), ""]


def shops_section(rom: Rom) -> list[str]:
    en, fr = rom.shop_names["en"], rom.shop_names["fr"]
    rows = [(number, en[number] if number < len(en) else "?", fr[number] if number < len(fr) else "?",
             ", ".join(item_label(rom, item) for item in items))
            for number, items in rom.shops.items()]
    return ["## Boutiques", "", f"Source : `ShopName.dat`, `shop.dat`. {len(rom.shops)} listes non vides.", "",
            *table(["N°", "Anglais", "Français", "Objets vendus"], rows), ""]


def chapter_label(chapter: int | None) -> str:
    if chapter is None:
        return "?"
    return {PROLOGUE: "prologue", AFTER_ENDING: "après la fin"}.get(chapter, str(chapter))


def chests_section(rom: Rom) -> list[str]:
    chests = rom.chests
    rows = []
    for chest in chests.values():
        code = chest.maps[0]
        _, source = rom.map_chapters.get(code, (None, "inconnu"))
        others = [item_label(rom, item, quantity) for k, (item, quantity) in enumerate(rom.treasure.get(chest.number, []))
                  if item and k != IZ_TYPE]
        rows.append((chest.number, ", ".join(chest.maps), rom.map_names.get(code, ""), chapter_label(chest.chapter),
                     source, rom.region_requirements.get(code, ""),
                     item_label(rom, *chest.content) if chest.content else "", ", ".join(others)))
    per_chapter = Counter(chapter_label(c.chapter) for c in chests.values())
    summary = ", ".join(f"{label} : {per_chapter[label]}" for label in
                        ["prologue", *map(str, range(1, CHAPTERS + 1)), "après la fin", "?"] if per_chapter[label])
    unplaced = sorted(set(rom.treasure) - set(chests))
    return ["## Coffres", "",
            (f"Source : `treasurebox.dat` (contenu), `mrobj` (fiches de type 3) reliées à un `0x4021 (4, n°…)` du script de "
            f"carte `.mbld` (C17). **{len(chests)} coffres posés**, chacun sur une seule carte ; cases avec un objet "
            f"jamais posées : {', '.join(map(str, unplaced)) or 'aucune'}. Objet = paire n° {IZ_TYPE} (`IZ_TYPE`)."),
            "",
            ("**Chapitre = hypothèse** (C19, C23) : chapitre où la carte devient accessible. Source : « graphe : région r » "
             "(atteinte depuis la carte générale), « cité » (1re scène de "
            "l'histoire qui cite la carte, pas avant son groupe mrXX), « région » (chapitre où son groupe est le plus "
            "cité), « voisin » (le plus tard des cartes qui y mènent), « après la fin » (`SCRIPTINFOMAP.TXT`), « vu en "
            "jeu », « inconnu » (« ? » : aucune source, souvent les anciennes régions d'IE2, #7). À vérifier en jeu."),
            "", f"Par chapitre : {summary}.", "",
            *table(["Coffre", "Carte", "Lieu", "Chapitre", "Source", "Exige", "Objet", "Autres paires"], rows), ""]


def keys_section(rom: Rom) -> list[str]:
    items = rom.items["en"]

    def name(item: int) -> str:
        return items[item].name if item in items else f"? ({item})"

    door_rows = [(f"{place} ({rom.map_names.get(place, '')}) → {target} ({rom.map_names.get(target, '')})", name(key),
                  ", ".join(map(str, behind)) or "aucun", "; ".join(rom.item_sources(key)) or "?")
                 for place, target, key, behind in rom.doors]
    exchange_rows = []
    for item, exchange in sorted(rom.exchanges.items()):
        effect = []
        if exchange.regions:
            effect.append("ouvre la région " + ", ".join(map(str, exchange.regions)) + " (carte du Japon)")
        if exchange.teams:
            effect.append("parcours de compétition, équipe(s) " + ", ".join(map(str, exchange.teams)))
        condition = f"étape ≥ {exchange.min_step}" if exchange.min_step else ""
        exchange_rows.append((f"{name(item)} ({item})", f"eve{exchange.script}", "; ".join(effect), condition,
                              exchange.message[:90], "; ".join(rom.item_sources(item)) or "?"))
    special = [i for i, item in items.items() if item.category in (0x09, 0x0C) and i not in rom.exchanges]
    other_rows = []
    for item in special:
        uses = rom.item_scripts.get(item, {})
        other_rows.append((f"{name(item)} ({item})", CATEGORIES.get(items[item].category, ""),
                           "; ".join(f"{kind} : {', '.join(places[:6])}" for kind, places in uses.items()) or "aucun script",
                           "; ".join(rom.item_sources(item)[:6]) or "?"))
    return ["## Objets clés et accès", "",
            ("Sources : portes `0x4021` des scripts de carte (clé = argument 22) ; scripts lancés quand on utilise un objet "
            "du sac (`eve35500001`–`35500021`, C20) ; commandes d'inventaire `0x404B` / `0x404C` (donne), `0x409D` "
            "(compte), `0x40A5` (retire) ; coffres et boutiques. Les scripts de débogage (`eve39…`) sont ignorés."), "",
            f"### Portes fermées à clé ({len(door_rows)})", "",
            *table(["Porte", "Clé", "Coffres derrière", "D'où vient la clé"], door_rows), "",
            f"### Objets à utiliser depuis le sac ({len(exchange_rows)})", "",
            *table(["Objet", "Script", "Effet", "Condition", "Message", "D'où il vient"], exchange_rows), "",
            f"### Autres objets clés et objets de l'histoire ({len(other_rows)})", "",
            *table(["Objet", "Catégorie", "Scripts", "D'où il vient"], other_rows), ""]


def world_map_section(rom: Rom) -> list[str]:
    rows = []
    for region_number, spots in sorted(rom.world_map.items()):
        for spot, maps in sorted(spots.items()):
            chapter, others = rom.spot_access(spot)
            rows.append((region_number, spot, ", ".join(maps), rom.map_names.get(maps[0], ""),
                         chapter_label(chapter) if chapter is not None else "",
                         others or ("" if chapter is not None else "?")))
    intro = (f"Source : script `eve{WORLD_MAP_SCRIPT}` (un cas `0x600D` par point, `0x4019` = carte d'arrivée), C22. "
             f"Point p → région (p − 1) // {REGION_SPOTS}. **Chaque point s'ouvre à part** : `0x4054 (p, p, x)`, souvent "
             "par une petite fonction du script (C87). Chapitre = celui où le point est ouvert pour de bon. « Ouvert "
             "par » : objet utilisé depuis le sac (C20) ou capitaine battu (`eve36…`, parcours « Exhibition Route »).")
    return ["## Carte générale", "", intro, "",
            *table(["Région", "Point", "Cartes d'arrivée", "Lieu", "Chapitre (histoire)", "Ouvert par"], rows), ""]


def maps_section(rom: Rom) -> list[str]:
    rows = []
    for code in sorted(rom.map_scripts):
        chapter, source = rom.map_chapters.get(code, (None, "inconnu"))
        exits = ", ".join(sorted({t if not k else f"{t} (clé {k})" for t, k in rom.links.get(code, [])}))
        rows.append((code, rom.map_names.get(code, ""), chapter_label(chapter), source,
                     rom.region_requirements.get(code, ""), exits))
    intro = ("Source : paquet `mr` (`mrXXyYY.mbld`, C17) ; nom du lieu = texte du repère de mini-carte `0x4037` des "
             "scripts `eve` ; sorties `0x4027` et portes `0x4021` (24 arguments, clé = argument 22). Chapitre : par le "
             "graphe d'abord (« graphe : point p » = atteinte sans clé depuis un point de la carte générale ouvert par "
             "l'histoire, C23, C87), sinon par les citations (C19). « Exige » : ce qui ouvre ce point quand l'histoire "
             "ne l'ouvre pas.")
    return ["## Cartes", "", intro, "", *table(["Carte", "Lieu", "Chapitre", "Source", "Exige", "Mène à"], rows), ""]


def chapters_section(rom: Rom) -> list[str]:
    rows = [(f"eve{script}", label) for script, label in rom.chapters]
    return ["## Débuts de chapitre", "", "Source : `inazuma3_ogre/data_iz/EVENTINFO.TXT` (libellés japonais).", "",
            *table(["Script", "Libellé"], rows), ""]


def build_markdown(rom: Rom) -> str:
    lines = [
        "# Noms et nombres tirés du jeu 3DS d'Inazuma Eleven 3",
        "",
        (f"Généré par `research/scripts/extract_rom_data.py` depuis *Team Ogre Attacks!* (`{PRODUCT_CODE}`, D10). "
        "**Ne pas modifier à la main.** Noms officiels anglais et français (D12)."),
        "",
        *formats_section(),
        *chapters_section(rom),
        *items_section(rom),
        *chests_section(rom),
        *keys_section(rom),
        *world_map_section(rom),
        *maps_section(rom),
        *shops_section(rom),
        *techniques_section(rom),
        *teams_section(rom),
    ]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str]) -> None:
    with Game() as game:
        if game.cart.product_code != PRODUCT_CODE:
            raise SystemExit(f"ROM inattendue : {game.cart.product_code} (attendu {PRODUCT_CODE})")
        content = build_markdown(Rom(game))
    if argv[:1] == ["--check"]:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit(f"{OUTPUT} n'est pas à jour : relancer extract_rom_data.py")
        print("à jour")
    else:
        OUTPUT.write_text(content, encoding="utf-8")
        print(f"écrit {OUTPUT} ({content.count(chr(10))} lignes)")


if __name__ == "__main__":
    main(sys.argv[1:])
