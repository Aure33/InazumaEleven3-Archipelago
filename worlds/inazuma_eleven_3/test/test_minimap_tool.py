import io
import json
import struct
import unittest
import zipfile
import zlib
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from ..minimap_tool import MAPS_FOLDER, SLOTS_FILE, ToolError, add_minimaps, decode, lz10


def minimap() -> bytes:
    """16 x 16 pixels, alternate black and white columns; the second cell is mirrored."""
    palette = struct.pack("<2H", 0, 0x7FFF)
    grid = struct.pack("<4H", 0, 1 << 10, 0, 0)
    return struct.pack("<7I", 3, 28, 4, 32, 8, 40, 32) + palette + grid + bytes([0x10] * 32)


def literal_lz10(data: bytes) -> bytes:
    return struct.pack("<I", 0x10 | len(data) << 8) + b"".join(b"\0" + data[k:k + 8] for k in range(0, len(data), 8))


def cartridge(product: bytes = b"CTR-P-AXGP", romfs_magic: bytes = b"IVFC") -> bytes:
    """A tiny cartridge image: NCSD, one NCCH partition, a RomFS with /archive_op.fa, and map2d in that archive."""
    body = literal_lz10(minimap())
    header = struct.pack("<4I", zlib.crc32(b"mr01b07_mn.pac_"), 0, len(body), struct.unpack_from("<I", body)[0])
    names = b"map2d.pkb\0map2d.pkh\0"
    folder = struct.pack("<IHHIIII", zlib.crc32(MAPS_FOLDER.encode()), 2, 0, 0, 0, 0, 0)
    files = struct.pack("<8I", 0, 0, len(header), len(body), 0, 10, 0, len(header))
    at_folders = 0x48
    at_files = at_folders + len(folder)
    at_names = at_files + len(files)
    at_data = at_names + len(names)
    archive = (struct.pack("<4s5I2HI", b"B123", at_folders, 0, at_files, at_names, at_data, 1, 0, 2).ljust(0x48, b"\0")
               + folder + files + names + header + body)
    file_name = "archive_op.fa".encode("utf-16-le")
    file_meta = struct.pack("<IIQQII", 0, 0xFFFFFFFF, 0, len(archive), 0xFFFFFFFF, len(file_name)) + file_name
    dir_meta = struct.pack("<6I", 0, 0xFFFFFFFF, 0xFFFFFFFF, 0, 0xFFFFFFFF, 0)
    level3 = struct.pack("<10I", 0x28, 0, 0, 0x28, len(dir_meta), 0, 0, 0x40, len(file_meta), 0x100)
    level3 = ((level3 + dir_meta).ljust(0x40, b"\0") + file_meta).ljust(0x100, b"\0") + archive
    romfs = bytearray(0x1000)
    struct.pack_into("<4sII", romfs, 0, romfs_magic, 0x10000, 0x20)
    struct.pack_into("<I", romfs, 0x4C, 12)
    image = bytearray(0x4200)
    image[0x100:0x104] = b"NCSD"
    struct.pack_into("<I", image, 0x120, 0x4000 // 0x200)
    image[0x4100:0x4104] = b"NCCH"
    image[0x4150:0x4150 + len(product)] = product
    struct.pack_into("<I", image, 0x41B0, 1)
    return bytes(image + romfs + level3)


class MinimapToolTest(unittest.TestCase):
    def run_tool(self, rom: bytes, slots: bool = True) -> tuple[int, Image.Image]:
        with TemporaryDirectory() as folder:
            rom_path, pack, out = (Path(folder, name) for name in ("a.3ds", "pack.zip", "out.zip"))
            rom_path.write_bytes(rom)
            board = io.BytesIO()
            Image.new("RGB", (40, 40), (60, 60, 70)).save(board, "PNG")
            with zipfile.ZipFile(pack, "w") as archive:
                archive.writestr("pack/manifest.json", "{}")
                archive.writestr("pack/images/maps/town.png", board.getvalue())
                if slots:
                    archive.writestr("pack/" + SLOTS_FILE, json.dumps({"slots": [
                        {"board": "town", "minimap": "mr01b07", "crop": [0, 0, 16, 16], "size": [16, 16], "at": [10, 10],
                         "nearest": True}]}))
            placed = add_minimaps(rom_path, pack, out)
            with zipfile.ZipFile(out) as archive:
                return placed, Image.open(io.BytesIO(archive.read("pack/images/maps/town.png"))).convert("RGB")

    def test_lz10_literals_and_copy(self) -> None:
        data = bytes([0x10, 12, 0, 0, 0x00]) + b"abcdefgh" + bytes([0x80, 0x10, 0x07])
        self.assertEqual(lz10(data), b"abcdefghabcd")
        with self.assertRaises(ToolError):
            lz10(b"\x00\x01\x00\x00")

    def test_decode_tiles_and_mirror(self) -> None:
        image = decode(minimap())
        self.assertEqual((16, 16), image.size)
        self.assertEqual([(0, 0, 0), (255, 255, 255), (255, 255, 255)], [image.getpixel((x, 0)) for x in (0, 1, 8)])

    def test_map_from_the_cartridge_goes_on_the_board(self) -> None:
        for product in (b"CTR-P-AXGP", b"CTR-P-AXBP", b"CTR-P-AXSP"):
            placed, board = self.run_tool(cartridge(product))
            self.assertEqual(1, placed)
            self.assertEqual([(60, 60, 70), (0, 0, 0), (255, 255, 255)], [board.getpixel((x, 10)) for x in (9, 10, 11)])

    def test_wrong_files_are_refused(self) -> None:
        for rom, slots in ((bytes(0x5000), True), (cartridge(b"CTR-P-XXXX"), True),
                           (cartridge(romfs_magic=b"\1\2\3\4"), True), (cartridge(), False)):
            with self.assertRaises(ToolError):
                self.run_tool(rom, slots)
