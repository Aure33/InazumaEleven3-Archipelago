"""Génère research/rom_names.md à partir du jeu 3DS *Team Ogre Attacks!* (D10, #4) : noms officiels anglais et
français (D12) des objets, techniques, équipes et boutiques, contenu des coffres, débuts de chapitre.

    research/.venv/bin/python research/scripts/extract_rom_data.py          # écrit research/rom_names.md
    research/.venv/bin/python research/scripts/extract_rom_data.py --check  # vérifie qu'il est à jour

Le fichier généré ne contient que des noms et des nombres, jamais d'octets de la ROM ; il ne se modifie pas à la main
(IE1 D19). Repris d'`extract_rom_data.py` d'IE2, avec les formats revus sur la 3DS (C7–C9). Le placement des coffres,
les cartes, les clés et les matchs viendront avec #5, #6, #7 et #8.
"""
from __future__ import annotations

import struct
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from level5 import unscramble
from rom3ds import Game
from rom_text import decode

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
SHOP_LIST = 32  # shop.dat : 32 u16 par boutique (n° = ligne de ShopName.dat)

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


def chests_section(rom: Rom) -> list[str]:
    rows = []
    for number, pairs in rom.treasure.items():
        content = chest_content(pairs)
        other = [item_label(rom, item, quantity) for k, (item, quantity) in enumerate(pairs) if item and k != IZ_TYPE]
        rows.append((number, item_label(rom, *content) if content else "", ", ".join(other)))
    return ["## Contenu des coffres", "",
            (f"Source : `treasurebox.dat`. {len(rom.treasure)} cases non vides. Objet donné = paire n° {IZ_TYPE} "
            "(`IZ_TYPE` d'`INAZUMA.INI`), règle d'IE2 à revérifier sur la 3DS. Où est chaque coffre et à quel chapitre : "
            "#5."), "", *table(["Coffre", "Objet", "Autres paires"], rows), ""]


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
