"""Tests de la lecture d'une image 3DS (ctr.py), sur des octets fabriqués (pas de ROM)."""
import io
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from ctr import blz_decompress, parse_romfs_meta, read_romfs_tree

NONE = 0xFFFFFFFF


def test_blz_literals_then_a_back_reference() -> None:
    # Lu de la fin : drapeaux 0x10 = 3 octets copiés (« c », « b », « a »), puis une référence u16 0xC000
    # (longueur 12 + 3 = 15, distance 0 + 3) : « abc » six fois.
    region = bytes([0x00, 0xC0]) + b"abc" + bytes([0x10])
    footer = struct.pack("<II", (len(region) + 8) | 8 << 24, 4)
    assert blz_decompress(region + footer) == b"abc" * 6


def test_blz_keeps_the_uncompressed_start() -> None:
    region = bytes([0x00, 0xC0]) + b"abc" + bytes([0x10])
    footer = struct.pack("<II", (len(region) + 8) | 8 << 24, 4)
    assert blz_decompress(b"HEAD" + region + footer) == b"HEAD" + b"abc" * 6


def _name(text: str) -> bytes:
    raw = text.encode("utf-16-le")
    return raw + b"\0" * (-len(raw) % 4)


def romfs_tables() -> tuple[bytes, bytes]:
    """Racine (fichier « a.bin », dossier « cro » avec « m.cro »)."""
    cro = _name("cro")
    root = struct.pack("<6I", 0, NONE, 0x18, 0, NONE, 0)
    sub = struct.pack("<6I", 0, NONE, NONE, 0x20 + len(_name("a.bin")), NONE, len("cro".encode("utf-16-le"))) + cro
    files = (struct.pack("<IIQQII", 0, NONE, 0, 5, NONE, 10) + _name("a.bin")
             + struct.pack("<IIQQII", 0x18, NONE, 8, 3, NONE, 10) + _name("m.cro"))
    return root + sub, files


def test_romfs_metadata_paths_and_positions() -> None:
    dirs, files = romfs_tables()
    tree = parse_romfs_meta(dirs, files, 0x1000)
    assert list(tree) == ["/a.bin", "/cro/m.cro"]
    assert (tree["/a.bin"].offset, tree["/a.bin"].size) == (0x1000, 5)
    assert (tree["/cro/m.cro"].offset, tree["/cro/m.cro"].size) == (0x1008, 3)


def test_romfs_level3_is_found_after_the_ivfc_header() -> None:
    dirs, files = romfs_tables()
    ivfc = bytearray(0x60)
    ivfc[:4] = b"IVFC"
    struct.pack_into("<I", ivfc, 0x08, 0x20)  # taille du hachage maître
    struct.pack_into("<I", ivfc, 0x4C, 12)  # blocs de 0x1000 : niveau 3 à 0x1000
    header = struct.pack("<10I", 0x28, 0, 0, 0x28, len(dirs), 0, 0, 0x28 + len(dirs), len(files), 0x100)
    level3 = header + dirs + files
    stream = io.BytesIO(bytes(ivfc) + b"\0" * (0x1000 - 0x60) + level3)
    tree = read_romfs_tree(stream, 0)
    assert tree["/cro/m.cro"].offset == 0x1000 + 0x100 + 8
