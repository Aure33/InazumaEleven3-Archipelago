"""Tests des formats Level-5 du jeu 3DS (level5.py), sur des octets fabriqués (pas de ROM)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from level5 import b123_header_size, build_b123, read_b123, scramble, unscramble


def test_b123_round_trip() -> None:
    files = {"common.arc": b"ARCV", "en/data_iz/logic/item.dat": b"\1\2\3\4\5", "en/data_iz/logic/x.STR": b"Hi"}
    archive = build_b123(files)
    tables = archive[:b123_header_size(archive)]
    read = read_b123(tables)
    assert sorted(read) == sorted(files)
    for path, content in files.items():
        entry = read[path]
        assert archive[entry.offset:entry.offset + entry.size] == content


def test_b123_rejects_a_bad_crc() -> None:
    archive = bytearray(build_b123({"en/item.dat": b"x"}))
    archive[0x48 + 24] ^= 1  # CRC du 1er fichier (la table des fichiers suit l'unique dossier)
    with pytest.raises(ValueError, match="CRC"):
        read_b123(bytes(archive))


def test_unscramble_inverts_scramble() -> None:
    for size in (1, 2, 3, 7, 14, 44, 72):
        data = bytes(range(size))
        assert unscramble(scramble(data)) == data


def test_zero_bytes_become_0xad() -> None:
    assert scramble(bytes(44)) == bytes([0xAD]) * 44


def test_byte_positions_seen_on_item_names() -> None:
    # Fiches de 44 octets : d'où vient chacun des 13 premiers octets en clair, relevé à la main sur « Mineral water »
    # et « Sports drink » (C8 ; le 14e est un octet nul dans les deux, donc ambigu). Les groupes d'échange dépendent
    # de la longueur : le test doit prendre 44 octets.
    labels = bytes(((x << 2 | x >> 6) & 0xFF) ^ 0xAD for x in range(44))
    assert list(unscramble(labels))[:13] == [1, 8, 5, 0, 11, 2, 13, 4, 3, 6, 9, 12, 7]
