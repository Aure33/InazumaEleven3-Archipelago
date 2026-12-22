"""Mini-cartes de l'écran du haut (`data_iz/map2d/map2d.pkb`), pour le pack PopTracker (#15, C89).

    research/.venv/bin/python research/scripts/minimaps.py render <dossier>          # une image PNG par carte
    research/.venv/bin/python research/scripts/minimaps.py pins [--check DOSSIER]    # → tools/poptracker_pins.json

Entrée du paquet : CRC32 de « mrXXyYY_mn.pac_ », compressée en LZ10, puis le format d'IE1 / IE2 : u32 nombre de blocs (3)
et (début, taille) de chaque bloc : palette de 16 couleurs BGR555, grille de cases u16 (n° de dessin bits 0-9, miroirs
bits 10 et 11), dessins 8 × 8 en 4 bits par point.

`pins` place chaque coffre sur la mini-carte de sa carte : centre de sa boîte dans le script de carte, passé par le
repère que le script `3504xxxx` de la carte donne au jeu (commande 0x4037 ; pixel = décalage + position × échelle /
2^24). Écrit des nombres seulement ; `--check` dessine chaque mini-carte avec ses points (hors du dépôt).
"""
from __future__ import annotations

import json
import sys
import zlib
from pathlib import Path

import ndspy.lz10
from extract_rom_data import OP_MINIMAP, Rom, chest_links, read_map_objects
from PIL import Image, ImageChops, ImageDraw
from rom3ds import Game
from ssd import read_crc_pack

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "worlds" / "inazuma_eleven_3"))
PINS = REPO / "tools" / "poptracker_pins.json"


def decode(raw: bytes) -> Image.Image:
    from minimap_tool import decode as decode_minimap
    return decode_minimap(raw)


def minimaps(rom: Rom) -> dict[str, Image.Image]:
    """Les mini-cartes des cartes qui en ont une, par code de carte."""
    entries = read_crc_pack(rom.get("map2d/map2d.pkh"), rom.get("map2d/map2d.pkb"))
    return {code: decode(ndspy.lz10.decompress(entries[key])) for code in sorted(rom.map_scripts)
            if (key := zlib.crc32(f"{code}_mn.pac_".encode())) in entries}


def frames(rom: Rom) -> dict[str, tuple[int, int, int, int]]:
    """Code de carte → (décalage X, décalage Z, échelle X, échelle Z), du premier script qui pose sa mini-carte."""
    found: dict[str, tuple[int, int, int, int]] = {}
    for number in sorted(rom.eve):
        code, texts = rom.script_texts(number)
        for ins in code:
            names = [raw for _, raw in sorted(texts.get(ins.number, []))]
            if ins.opcode == OP_MINIMAP and len(ins.args) == 8 and names and names[0].startswith(b"mr"):
                found.setdefault(names[0].decode("latin-1").removesuffix("_mn"), ins.args[3:7])
    return found


def chest_positions(rom: Rom) -> dict[int, dict[str, tuple[int, int]]]:
    """N° de coffre → {carte : (x, z)} : centre de sa boîte, dans le repère des positions du jeu (1/4096)."""
    positions: dict[int, dict[str, tuple[int, int]]] = {}
    for code, data in rom.crc_pack("mrobj", "{}obj.dat").items():
        if code not in rom.map_scripts:
            continue
        objects = read_map_objects(data)
        script = rom.map_scripts[code][0]
        for link in chest_links(script):
            box = script[script.index(link) - 1]
            if (chest := objects.get(link.args[1])) is not None:
                positions.setdefault(chest, {})[code] = (box.args[1], box.args[3])
    return positions


def content_box(image: Image.Image) -> tuple[int, int, int, int]:
    """Cadre utile d'une mini-carte : sans la bordure unie (couleur du coin haut gauche)."""
    border = Image.new("RGB", image.size, image.getpixel((0, 0)))
    return ImageChops.difference(image, border).getbbox() or (0, 0, *image.size)


def pins(rom: Rom, check: Path | None) -> None:
    images, found = minimaps(rom), frames(rom)
    maps: dict[str, list[int]] = {}
    chests: dict[str, dict[str, list[float]]] = {}
    for number, places in sorted(chest_positions(rom).items()):
        for code, (x, z) in sorted(places.items()):
            if code not in images or code not in found:
                print(f"coffre {number} ({code}) : {'pas de mini-carte' if code not in images else 'pas de repère'}")
                continue
            ox, oz, sx, sz = found[code]
            maps[code] = list(content_box(images[code]))
            chests.setdefault(str(number), {})[code] = [round(ox + x * sx / 2 ** 24, 1), round(oz + z * sz / 2 ** 24, 1)]
    PINS.write_text(json.dumps({"maps": dict(sorted(maps.items())), "chests": chests}, indent=None,
                               separators=(", ", ": ")).replace("}, \"", "},\n\"").replace("], \"mr", "],\n\"mr") + "\n",
                    encoding="utf-8")
    print(f"{PINS} : {len(chests)} coffres sur {len(maps)} cartes")
    outside = [(n, m, pos) for n, places in chests.items() for m, pos in places.items()
               if not (maps[m][0] <= pos[0] <= maps[m][2] and maps[m][1] <= pos[1] <= maps[m][3])]
    print(f"points hors du cadre : {outside}")
    if check:
        check.mkdir(parents=True, exist_ok=True)
        for code in maps:
            image = images[code].resize((images[code].width * 2, images[code].height * 2), Image.NEAREST)
            draw = ImageDraw.Draw(image)
            for number, places in chests.items():
                if code in places:
                    px, py = (2 * v for v in places[code])
                    draw.ellipse((px - 7, py - 7, px + 7, py + 7), outline=(255, 0, 0), width=3)
                    draw.text((px + 9, py - 7), number, fill=(255, 0, 0))
            image.save(check / f"{code}.png")


def main(argv: list[str]) -> None:
    if argv[:1] == ["render"] and len(argv) == 2:
        out = Path(argv[1])
        out.mkdir(parents=True, exist_ok=True)
        with Game() as game:
            found = minimaps(Rom(game))
        for name, image in found.items():
            image.save(out / f"{name}.png")
        print(f"{len(found)} mini-cartes dans {out}")
    elif argv[:1] == ["pins"]:
        with Game() as game:
            pins(Rom(game), Path(argv[2]) if argv[1:2] == ["--check"] and len(argv) == 3 else None)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
