"""Formats Level-5 du jeu 3DS (#4) : l'archive `B123` (`/archive_op.fa`) et le brouillage des fiches d'objets.

## Archive `B123` (C7)
En-tête de 0x48 octets (u32 sauf mention) :
    +0x00 « B123 »             +0x04 position de la table des dossiers (0x48)
    +0x08 table des CRC des dossiers   +0x0C table des fichiers   +0x10 table des noms   +0x14 début des données
    +0x18 u16 nombre de dossiers  +0x1A u16 nombre de CRC de dossiers  +0x1C nombre de fichiers
Les tables ne sont pas compressées.
- Dossier, 24 octets : CRC32 du chemin, u16 nombre de fichiers, u16 nombre de sous-dossiers, position des noms de ses
  fichiers (dans la table des noms), n° de son premier fichier, n° de son premier sous-dossier, position de son chemin.
  Le chemin est complet, terminé par « / » (« en/inazuma3_ogre/data_iz/logic/ ») ; la racine a un chemin vide (son
  CRC n'est pas celui du texte vide : il n'est pas vérifié).
- Fichier, 16 octets : CRC32 du nom, position du nom (après celle des noms du dossier), position des données (après le
  début des données), taille.
- Noms : terminés par un octet nul, en Shift-JIS (quelques noms japonais). **CRC32 du nom en minuscules** (zlib).
Les fichiers ne sont pas compressés par l'archive elle-même (certains le sont par leur propre format, ex. `.pac_`).

## Fiches brouillées (C8)
`data_iz/logic/item.dat` (fiches de 44 octets) est brouillé, comme sur la ROM DS japonaise. Le jeu le remet en clair
fiche par fiche avec la fonction à 0x18B138 de `cro/ina_main3ogre.cro` (appelée avec 0x2C = 44, et 0x48 = 72 pour une
autre table) : chaque octet XOR 0xAD puis rotation de 2 bits à droite, puis échange des octets 0 et k−1 de chaque groupe
de k octets, pour k = 3 (si n > 2), 5 (si n > 4), 7 (si n > 6), enfin 2 (si n > 1). `unscramble` refait ce calcul.
"""
from __future__ import annotations

import struct
import zlib
from dataclasses import dataclass

B123_MAGIC = b"B123"
B123_HEADER = 0x48
DIR_ENTRY = 24
FILE_ENTRY = 16


@dataclass(frozen=True)
class ArchiveFile:
    path: str
    offset: int
    """Position dans l'archive (début des données compris)."""
    size: int


def b123_header_size(header: bytes) -> int:
    """Octets à lire au début de l'archive pour avoir toutes ses tables (jusqu'au début des données)."""
    if header[:4] != B123_MAGIC:
        raise ValueError("pas une archive B123")
    return struct.unpack_from("<I", header, 0x14)[0]


def read_b123(tables: bytes, check_crc: bool = True) -> dict[str, ArchiveFile]:
    """Lit les tables d'une archive `B123` (ses `b123_header_size` premiers octets) : chemin → fichier."""
    if tables[:4] != B123_MAGIC:
        raise ValueError("pas une archive B123")
    dir_offset, _, file_offset, name_offset, data_offset = struct.unpack_from("<5I", tables, 4)
    dir_count = struct.unpack_from("<H", tables, 0x18)[0]
    file_count = struct.unpack_from("<I", tables, 0x1C)[0]
    names = tables[name_offset:data_offset]

    def name_at(offset: int) -> bytes:
        return names[offset:names.index(b"\0", offset)]

    files: dict[str, ArchiveFile] = {}
    for d in range(dir_count):
        crc, count, _, names_start, first, _, path_offset = struct.unpack_from(
            "<IHHIIII", tables, dir_offset + d * DIR_ENTRY)
        directory = name_at(path_offset)
        if check_crc and directory and zlib.crc32(directory.lower()) != crc:  # racine : CRC non vérifié
            raise ValueError(f"CRC du dossier {directory!r} faux")
        for f in range(first, first + count):
            if f >= file_count:
                raise ValueError(f"dossier {directory!r} : fichier n° {f} hors table")
            file_crc, name, offset, size = struct.unpack_from("<4I", tables, file_offset + f * FILE_ENTRY)
            raw = name_at(names_start + name)
            if check_crc and zlib.crc32(raw.lower()) != file_crc:
                raise ValueError(f"CRC du fichier {raw!r} faux")
            path = (directory + raw).decode("cp932")
            files[path] = ArchiveFile(path, data_offset + offset, size)
    return dict(sorted(files.items()))


def _ror2(byte: int) -> int:
    return (byte >> 2 | byte << 6) & 0xFF


def unscramble(data: bytes) -> bytes:
    """Remet en clair une fiche brouillée (voir la doc du module) ; `data` = la fiche entière."""
    out = bytearray(_ror2(byte ^ 0xAD) for byte in data)
    n = len(out)
    for k in (3, 5, 7):
        if n > k - 1:
            for start in range(0, n // k * k, k):
                out[start], out[start + k - 1] = out[start + k - 1], out[start]
    if n > 1:
        for start in range(0, n // 2 * 2, 2):
            out[start], out[start + 1] = out[start + 1], out[start]
    return bytes(out)


def scramble(data: bytes) -> bytes:
    """Inverse d'`unscramble` (pour les tests) : échanges dans l'ordre inverse, puis rotation à gauche et XOR."""
    out = bytearray(data)
    n = len(out)
    if n > 1:
        for start in range(0, n // 2 * 2, 2):
            out[start], out[start + 1] = out[start + 1], out[start]
    for k in (7, 5, 3):
        if n > k - 1:
            for start in range(0, n // k * k, k):
                out[start], out[start + k - 1] = out[start + k - 1], out[start]
    return bytes(((byte << 2 | byte >> 6) & 0xFF) ^ 0xAD for byte in out)


def build_b123(files: dict[str, bytes]) -> bytes:
    """Fabrique une petite archive `B123` (pour les tests sans ROM) ; un seul niveau de dossiers suffit."""
    directories: dict[str, list[str]] = {}
    for path in files:
        directory, _, name = path.rpartition("/")
        directories.setdefault(directory + "/" if directory else "", []).append(name)
    names = bytearray(b"\0")
    dir_entries = bytearray()
    file_entries = bytearray()
    data = bytearray()
    index = 0
    for directory, members in directories.items():
        path_offset = len(names) if directory else 0
        if directory:
            names += directory.encode() + b"\0"
        names_start = len(names)
        dir_entries += struct.pack("<IHHIIII", zlib.crc32(directory.lower().encode()), len(members), 0, names_start,
                                   index, 0, path_offset)
        for name in members:
            content = files[(directory + name)]
            file_entries += struct.pack("<4I", zlib.crc32(name.lower().encode()), len(names) - names_start, len(data),
                                        len(content))
            names += name.encode() + b"\0"
            data += content + b"\0" * (-len(content) % 4)
            index += 1
    dir_offset = B123_HEADER
    file_offset = dir_offset + len(dir_entries)
    name_offset = file_offset + len(file_entries)
    data_offset = name_offset + len(names)
    header = bytearray(B123_HEADER)
    header[:4] = B123_MAGIC
    struct.pack_into("<5I", header, 4, dir_offset, file_offset, file_offset, name_offset, data_offset)
    struct.pack_into("<HHI", header, 0x18, len(directories), 0, index)
    return bytes(header + dir_entries + file_entries + names + data)
