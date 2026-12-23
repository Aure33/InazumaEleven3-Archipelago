"""Add the game's minimaps to the PopTracker pack, from the player's own ROM.

The pack of a release has the maps. One built without the ROM (by the CI, so the `dev` pre-release just after an update)
shows grey boxes instead: this tool fills them.
This tool reads them from the player's ROM (a decrypted .3ds dump of one of the three European cartridges) and pastes
them on the pack's boards. The ROM is only read. Nothing from it is kept anywhere but in the pack the player gets.

Run it from the Archipelago Launcher ("Inazuma Eleven 3 PopTracker maps") or by hand:
    python minimap_tool.py <ROM .3ds> <pack .zip> [<new pack .zip>]
It needs Pillow only (Archipelago has it). The pack says where each map goes in images/maps/minimap_slots.json.
"""
from __future__ import annotations

import io
import json
import struct
import sys
import zipfile
import zlib
from pathlib import Path
from typing import BinaryIO

from PIL import Image

SLOTS_FILE = "images/maps/minimap_slots.json"
PRODUCT_CODES = (b"CTR-P-AXGP", b"CTR-P-AXBP", b"CTR-P-AXSP")
"""Team Ogre Attacks!, Bomb Blast and Lightning Bolt (Europe). Each holds the maps of the three games."""
MEDIA_UNIT = 0x200
NONE = 0xFFFFFFFF
MAPS_FOLDER = "inazuma3_ogre/data_iz/map2d/"


class ToolError(Exception):
    """Something the player can fix: a wrong file."""


class Rom:
    """The Level-5 archive (/archive_*.fa, format B123) in the file system of a decrypted 3DS cartridge image."""

    def __init__(self, file: BinaryIO, name: str) -> None:
        self.file = file
        header = self.at(0, 0x200)
        ncch = struct.unpack_from("<I", header, 0x120)[0] * MEDIA_UNIT if header[0x100:0x104] == b"NCSD" else 0
        partition = self.at(ncch, 0x200)
        if not ncch or partition[0x100:0x104] != b"NCCH" or partition[0x150:0x15A] not in PRODUCT_CODES:
            raise ToolError(f"{name} is not a supported Inazuma Eleven 3 ROM: use a .3ds dump of the European cartridge "
                            "of Team Ogre Attacks!, Bomb Blast or Lightning Bolt.")
        romfs = ncch + struct.unpack_from("<I", partition, 0x1B0)[0] * MEDIA_UNIT
        ivfc = self.at(romfs, 0x60)
        if ivfc[:4] != b"IVFC":
            raise ToolError(f"{name} is encrypted: use a decrypted dump (the one that runs in BizHawk).")
        block = 1 << struct.unpack_from("<I", ivfc, 0x4C)[0]
        level3 = romfs + (0x60 + struct.unpack_from("<I", ivfc, 0x08)[0] + block - 1) // block * block
        self.archive = self.find_archive(level3)

    def at(self, offset: int, size: int) -> bytes:
        self.file.seek(offset)
        return self.file.read(size)

    def find_archive(self, level3: int) -> int:
        """Position of the archive, a file of the root folder."""
        _, _, _, folders, _, _, _, files, files_size, data = struct.unpack("<10I", self.at(level3, 0x28))
        entry = struct.unpack("<5I", self.at(level3 + folders, 0x14))[3]  # first file of the root folder
        table = self.at(level3 + files, files_size)
        while entry != NONE:
            _, sibling, offset, _, _, length = struct.unpack_from("<IIQQII", table, entry)
            name = table[entry + 0x20:entry + 0x20 + length].decode("utf-16-le")
            if name.startswith("archive_") and name.endswith(".fa"):
                return level3 + data + offset
            entry = sibling
        raise ToolError("The ROM has no game archive: is it an unmodified dump?")

    def folder(self, path: str) -> dict[str, tuple[int, int]]:
        """File name -> (position, size) of the files of one folder of the archive."""
        magic, folders, _, files, names, data = struct.unpack("<4s5I", self.at(self.archive, 0x18))
        if magic != b"B123":
            raise ToolError("The game archive is not in the expected format.")
        count = struct.unpack("<H", self.at(self.archive + 0x18, 2))[0]
        crc = zlib.crc32(path.encode())
        for k in range(count):
            key, file_count, _, names_at, first, _, _ = struct.unpack("<IHHIIII", self.at(self.archive + folders + 24 * k, 24))
            if key == crc:
                break
        else:
            return {}
        found = {}
        for k in range(file_count):
            _, name_at, offset, size = struct.unpack("<4I", self.at(self.archive + files + 16 * (first + k), 16))
            name = self.at(self.archive + names + names_at + name_at, 64).split(b"\0")[0].decode("ascii", "replace")
            found[name] = (self.archive + data + offset, size)
        return found


def lz10(data: bytes) -> bytes:
    """Nintendo LZ10 decompression (the type 0x10 of the BIOS)."""
    if not data or data[0] != 0x10:
        raise ToolError("An entry of the ROM is not in the expected format.")
    size = int.from_bytes(data[1:4], "little")
    out = bytearray()
    at = 4
    while len(out) < size:
        flags = data[at]
        at += 1
        for bit in range(8):
            if len(out) >= size:
                break
            if flags & (0x80 >> bit):
                length = (data[at] >> 4) + 3
                distance = ((data[at] & 15) << 8 | data[at + 1]) + 1
                at += 2
                for _ in range(length):
                    out.append(out[-distance])
            else:
                out.append(data[at])
                at += 1
    return bytes(out[:size])


def decode(raw: bytes) -> Image.Image:
    """A minimap: a 16-colour BGR555 palette, a grid of tiles (tile in bits 0-9, mirrors in bits 10 and 11), 8 x 8 tiles."""
    count = struct.unpack_from("<I", raw, 0)[0]
    (palette_at, palette_size), (grid_at, grid_size), (tiles_at, _) = (struct.unpack_from("<2I", raw, 4 + 8 * i)
                                                                       for i in range(count))
    colours = [struct.unpack_from("<H", raw, palette_at + 2 * i)[0] for i in range(palette_size // 2)]
    rgb = [((c & 31) * 255 // 31, (c >> 5 & 31) * 255 // 31, (c >> 10 & 31) * 255 // 31) for c in colours]
    side = int((grid_size // 2) ** 0.5)
    image = Image.new("RGB", (side * 8, side * 8))
    pixels = image.load()
    for cell in range(side * side):
        entry = struct.unpack_from("<H", raw, grid_at + 2 * cell)[0]
        tile, mirror_x, mirror_y = entry & 0x3FF, entry >> 10 & 1, entry >> 11 & 1
        left, top = (cell % side) * 8, (cell // side) * 8
        for y in range(8):
            for x in range(8):
                byte = raw[tiles_at + tile * 32 + y * 4 + x // 2]
                pixels[left + (7 - x if mirror_x else x), top + (7 - y if mirror_y else y)] = \
                    rgb[byte >> 4 if x & 1 else byte & 15]
    return image


def read_minimaps(rom: Rom, map_codes: set[str]) -> dict[str, Image.Image]:
    """The minimaps of these maps. An entry of the pack: CRC32 of the file name, offset, size, first word of the data."""
    files = rom.folder(MAPS_FOLDER)
    if not {"map2d.pkh", "map2d.pkb"} <= set(files):
        raise ToolError("The ROM has no minimaps: is it an unmodified dump?")
    header = rom.at(*files["map2d.pkh"])
    entries = {key: (offset, size) for key, offset, size, _ in struct.iter_unpack("<4I", header[:len(header) // 16 * 16])}
    body = files["map2d.pkb"][0]
    found = {}
    for code in map_codes:
        offset, size = entries.get(zlib.crc32(f"{code}_mn.pac_".encode()), (0, 0))
        if size:
            found[code] = decode(lz10(rom.at(body + offset, size)))
    return found


def add_minimaps(rom_path: Path, pack_path: Path, out_path: Path) -> int:
    """Write `out_path`: the pack with the minimaps of the ROM on its boards. Returns how many maps were placed."""
    try:
        archive = zipfile.ZipFile(pack_path)
    except (zipfile.BadZipFile, OSError) as error:
        raise ToolError(f"{pack_path.name} is not a zip file.") from error
    with archive:
        names = archive.namelist()
        roots = {name[:-len(SLOTS_FILE)] for name in names if name.endswith(SLOTS_FILE)}
        if len(roots) != 1:
            raise ToolError(f"{pack_path.name} is not the PopTracker pack of Inazuma Eleven 3 (or it is too old: "
                            "download the pack of the latest release).")
        root = roots.pop()
        slots = json.loads(archive.read(root + SLOTS_FILE))["slots"]
        with rom_path.open("rb") as file:
            minimaps = read_minimaps(Rom(file, rom_path.name), {slot["minimap"] for slot in slots})
        boards: dict[str, Image.Image] = {}
        placed = 0
        for slot in slots:
            board = boards.get(slot["board"])
            if board is None:
                board = boards[slot["board"]] = Image.open(io.BytesIO(archive.read(f"{root}images/maps/{slot['board']}.png"))
                                                           ).convert("RGB")
            image = minimaps.get(slot["minimap"])
            if image is None:
                continue
            image = image.crop(tuple(slot["crop"])).resize(tuple(slot["size"]),
                                                           Image.NEAREST if slot["nearest"] else Image.LANCZOS)
            board.paste(image, tuple(slot["at"]))
            placed += 1
        if not placed:
            raise ToolError("No map could be placed: the ROM does not match the pack.")
        replaced = {f"{root}images/maps/{name}.png" for name in boards}
        temporary = out_path.with_name(out_path.name + ".part")
        with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as out:
            for info in archive.infolist():
                if info.filename not in replaced:
                    out.writestr(info, archive.read(info.filename))
            for name, board in boards.items():
                data = io.BytesIO()
                board.save(data, "PNG")
                out.writestr(f"{root}images/maps/{name}.png", data.getvalue())
    temporary.replace(out_path)
    return placed


def launch() -> None:
    """The Launcher button: pick the ROM, pick the pack, write the pack with the maps next to it."""
    from Utils import messagebox, open_filename

    title = "Inazuma Eleven 3 PopTracker maps"
    rom = open_filename("Select your Inazuma Eleven 3 ROM (only read, never changed)", (("Nintendo 3DS ROM", (".3ds",)),))
    if not rom:
        return
    pack = open_filename("Select the PopTracker pack (inazuma_eleven_3_poptracker.zip)", (("Pack", (".zip",)),))
    if not pack:
        return
    pack_path = Path(pack)
    out_path = pack_path.with_name(pack_path.stem + "_maps.zip")
    try:
        placed = add_minimaps(Path(rom), pack_path, out_path)
    except (ToolError, OSError, struct.error) as error:
        messagebox(title, str(error), error=True)
        return
    messagebox(title, f"Done: {placed} maps added.\n\nNew pack: {out_path}\n\nPut it in the PopTracker packs folder "
                      "(instead of the pack without maps) and reopen PopTracker.")


def main(argv: list[str]) -> None:
    if len(argv) not in (2, 3):
        print(__doc__)
        return
    pack = Path(argv[1])
    out = Path(argv[2]) if len(argv) == 3 else pack.with_name(pack.stem + "_maps.zip")
    try:
        print(f"{add_minimaps(Path(argv[0]), pack, out)} maps added: {out}")
    except ToolError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main(sys.argv[1:])
