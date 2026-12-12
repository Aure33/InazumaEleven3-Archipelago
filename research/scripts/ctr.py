"""Lecture d'une image de cartouche 3DS décryptée (`.3ds`, format NCSD), sans bibliothèque externe (#4).

Une image `.3ds` contient jusqu'à 8 partitions NCCH ; la n° 0 est le jeu. Une NCCH contient :
- l'ExeFS (« système de fichiers exécutable ») : le code `.code` (ARM11, souvent compressé « LZ inversé »), l'icône, la
  bannière ;
- la RomFS : l'arborescence des fichiers du jeu (`/archive_op.fa`, `/cro/…`), protégée par un arbre de hachages IVFC
  dont seul le niveau 3 contient les données.
L'image doit être décryptée (drapeau NoCrypto, C5) : ce module ne déchiffre rien.

    python3 research/scripts/ctr.py info                 # en-têtes de la ROM de travail (paths.ROM)
    python3 research/scripts/ctr.py ls [préfixe]         # fichiers de la RomFS (taille, chemin)
    python3 research/scripts/ctr.py exefs                # contenu de l'ExeFS
"""
from __future__ import annotations

import struct
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO, Self

MEDIA_UNIT = 0x200


@dataclass(frozen=True)
class RomFsFile:
    path: str
    offset: int
    """Position absolue dans l'image."""
    size: int


@dataclass(frozen=True)
class CodeInfo:
    """Adresses de chargement du code, lues dans l'en-tête étendu (exheader)."""
    text_address: int
    text_size: int
    ro_address: int
    ro_size: int
    data_address: int
    data_size: int
    bss_size: int
    compressed: bool


def blz_decompress(data: bytes) -> bytes:
    """Décompresse le « LZ inversé » (backward LZ) du `.code` : on lit et on écrit de la fin vers le début.

    Pied de 8 octets : u32 (taille de la zone compressée sur 24 bits | longueur du pied sur 8 bits), u32 (octets en plus
    une fois décompressé). Chaque octet de drapeaux règle 8 éléments, bit 7 d'abord : 0 = octet copié, 1 = référence
    u16 (longueur = bits 12–15 + 3, distance = bits 0–11 + 3, vers la fin du tampon).
    """
    if len(data) < 8:
        raise ValueError("données trop courtes pour un pied LZ inversé")
    top_bottom, extra = struct.unpack_from("<II", data, len(data) - 8)
    compressed_size = top_bottom & 0xFFFFFF
    footer_size = top_bottom >> 24
    out = bytearray(data) + bytearray(extra)
    source = len(data) - footer_size
    destination = len(out)
    end = len(data) - compressed_size
    while source > end:
        source -= 1
        flags = out[source]
        for _ in range(8):
            if source <= end:
                break
            if flags & 0x80:
                source -= 2
                value = out[source] | out[source + 1] << 8
                length = (value >> 12) + 3
                distance = (value & 0xFFF) + 3
                for _ in range(length):
                    destination -= 1
                    if destination < end:
                        break
                    out[destination] = out[destination + distance]
            else:
                source -= 1
                destination -= 1
                out[destination] = out[source]
            flags = (flags << 1) & 0xFF
    return bytes(out)


class Cartridge:
    """Image `.3ds` ouverte en lecture ; la partition 0 (le jeu)."""

    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)
        self._file: BinaryIO = open(self.path, "rb")  # noqa: SIM115 - gardé ouvert, fermé par close()
        header = self.read(0, 0x200)
        if header[0x100:0x104] != b"NCSD":
            raise ValueError(f"{self.path} n'est pas une image NCSD (.3ds)")
        self.ncch = struct.unpack_from("<I", header, 0x120)[0] * MEDIA_UNIT
        ncch = self.read(self.ncch, 0x200)
        if ncch[0x100:0x104] != b"NCCH":
            raise ValueError("partition 0 : pas d'en-tête NCCH")
        self.product_code = ncch[0x150:0x160].rstrip(b"\0").decode("ascii")
        self.title_id = struct.unpack_from("<Q", ncch, 0x118)[0]
        self.no_crypto = bool(ncch[0x18F] & 0x04)
        self.exheader = self.read(self.ncch + 0x200, 0x400) if struct.unpack_from("<I", ncch, 0x180)[0] else b""
        self.exefs = self.ncch + struct.unpack_from("<I", ncch, 0x1A0)[0] * MEDIA_UNIT
        self.romfs = self.ncch + struct.unpack_from("<I", ncch, 0x1B0)[0] * MEDIA_UNIT
        self._files: dict[str, RomFsFile] | None = None

    def close(self) -> None:
        self._file.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def read(self, offset: int, size: int) -> bytes:
        self._file.seek(offset)
        return self._file.read(size)

    # --- ExeFS ---
    def exefs_entries(self) -> dict[str, tuple[int, int]]:
        """Nom → (position absolue, taille)."""
        header = self.read(self.exefs, 0x200)
        entries = {}
        for k in range(10):
            name, offset, size = struct.unpack_from("<8sII", header, k * 16)
            if size:
                entries[name.rstrip(b"\0").decode("ascii")] = (self.exefs + 0x200 + offset, size)
        return entries

    def code_info(self) -> CodeInfo:
        e = self.exheader
        return CodeInfo(
            text_address=struct.unpack_from("<I", e, 0x10)[0], text_size=struct.unpack_from("<I", e, 0x18)[0],
            ro_address=struct.unpack_from("<I", e, 0x20)[0], ro_size=struct.unpack_from("<I", e, 0x28)[0],
            data_address=struct.unpack_from("<I", e, 0x30)[0], data_size=struct.unpack_from("<I", e, 0x38)[0],
            bss_size=struct.unpack_from("<I", e, 0x3C)[0], compressed=bool(e[0x0D] & 1),
        )

    def code(self) -> bytes:
        """`.code` décompressé : .text, puis .rodata, puis .data, chacun à sa page (0x1000) comme en mémoire."""
        offset, size = self.exefs_entries()[".code"]
        data = self.read(offset, size)
        return blz_decompress(data) if self.code_info().compressed else data

    # --- RomFS ---
    def files(self) -> dict[str, RomFsFile]:
        """Tous les fichiers de la RomFS, par chemin (« /archive_op.fa »)."""
        if self._files is None:
            self._files = read_romfs_tree(self._file, self.romfs)
        return self._files

    def read_file(self, path: str, start: int = 0, size: int | None = None) -> bytes:
        entry = self.files()[path]
        size = entry.size - start if size is None else min(size, entry.size - start)
        return self.read(entry.offset + start, size)


def romfs_level3(stream: BinaryIO, romfs: int) -> int:
    """Position du niveau 3 de l'IVFC (les vraies données de la RomFS)."""
    stream.seek(romfs)
    ivfc = stream.read(0x60)
    if ivfc[:4] != b"IVFC":
        raise ValueError("RomFS : pas d'en-tête IVFC")
    master_hash_size = struct.unpack_from("<I", ivfc, 0x08)[0]
    block = 1 << struct.unpack_from("<I", ivfc, 0x4C)[0]
    return romfs + (0x60 + master_hash_size + block - 1) // block * block


def read_romfs_tree(stream: BinaryIO, romfs: int) -> dict[str, RomFsFile]:
    level3 = romfs_level3(stream, romfs)
    stream.seek(level3)
    header = struct.unpack("<10I", stream.read(0x28))
    dir_meta_offset, dir_meta_size = header[3], header[4]
    file_meta_offset, file_meta_size, data_offset = header[7], header[8], header[9]
    stream.seek(level3 + dir_meta_offset)
    dirs = stream.read(dir_meta_size)
    stream.seek(level3 + file_meta_offset)
    files_meta = stream.read(file_meta_size)
    return parse_romfs_meta(dirs, files_meta, level3 + data_offset)


def _name(table: bytes, offset: int, fixed: int) -> str:
    length = struct.unpack_from("<I", table, offset + fixed - 4)[0]
    return table[offset + fixed:offset + fixed + length].decode("utf-16-le")


def parse_romfs_meta(dirs: bytes, files_meta: bytes, data_start: int) -> dict[str, RomFsFile]:
    """Parcourt les tables de métadonnées : dossier = (parent, frère, 1er sous-dossier, 1er fichier, hachage suivant,
    longueur du nom, nom UTF-16) ; fichier = (parent, frère, position u64, taille u64, hachage suivant, longueur, nom).
    Les valeurs 0xFFFFFFFF marquent « aucun »."""
    none = 0xFFFFFFFF
    result: dict[str, RomFsFile] = {}
    stack = [(0, "")]
    while stack:
        directory, prefix = stack.pop()
        _, _, child, first_file, _ = struct.unpack_from("<5I", dirs, directory)
        f = first_file
        while f != none:
            _, sibling, offset, size, _ = struct.unpack_from("<IIQQI", files_meta, f)
            path = prefix + "/" + _name(files_meta, f, 0x20)
            result[path] = RomFsFile(path, data_start + offset, size)
            f = sibling
        d = child
        while d != none:
            sibling = struct.unpack_from("<I", dirs, d + 4)[0]
            stack.append((d, prefix + "/" + _name(dirs, d, 0x18)))
            d = sibling
    return dict(sorted(result.items()))


def main(argv: list[str]) -> None:
    from paths import ROM

    if not argv or argv[0] not in ("info", "ls", "exefs"):
        raise SystemExit(__doc__)
    with Cartridge(ROM) as cart:
        if argv[0] == "info":
            print(f"{cart.product_code}  Title ID {cart.title_id:016X}  NoCrypto={cart.no_crypto}")
            print(f"NCCH 0x{cart.ncch:X}  ExeFS 0x{cart.exefs:X}  RomFS 0x{cart.romfs:X}")
            info = cart.code_info()
            for name in ("text", "ro", "data"):
                print(f".{name:5s} 0x{getattr(info, name + '_address'):08X} taille 0x{getattr(info, name + '_size'):X}")
            print(f".bss  taille 0x{info.bss_size:X}  code compressé={info.compressed}")
        elif argv[0] == "exefs":
            for name, (offset, size) in cart.exefs_entries().items():
                print(f"{name:10s} 0x{offset:X} {size}")
        else:
            prefix = argv[1] if len(argv) > 1 else ""
            for path, entry in cart.files().items():
                if path.startswith(prefix):
                    print(f"{entry.size:12d} {path}")


if __name__ == "__main__":
    main(sys.argv[1:])
