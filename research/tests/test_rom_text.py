"""Tests du décodage du texte (sans la ROM : octets recopiés des tables, voir research/rom_names.md)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from rom_text import ACCENTS, SEEN_ACCENTS, cstring, decode, plain


def test_accents_seen_in_the_rom() -> None:
    assert decode(b"Eau min\xbarale", accents=True) == "Eau minérale"
    assert decode(b"fra\xbfche", accents=True) == "fraîche"
    assert decode(b"coll\xb9ge", accents=True) == "collège"
    assert decode(b"Voyage \xb1 la Royal Academy!", accents=True) == "Voyage à la Royal Academy!"
    assert decode(b"rue commer\xb8ante", accents=True) == "rue commerçante"
    assert decode(b"h\xc5pital", accents=True) == "hôpital"
    assert decode(b"gr\xb3ce", accents=True) == "grâce"
    assert decode(b"m\xbbl\xbae", accents=True) == "mêlée"
    assert decode(b"No\xbcl", accents=True) == "Noël"
    assert decode(b"Samoura\xc0", accents=True) == "Samouraï"
    assert decode(b"O\xc9 est-il", accents=True) == "Où est-il"
    assert decode(b"co\xcbte", accents=True) == "coûte"


def test_every_seen_accent_is_in_the_table() -> None:
    assert set(SEEN_ACCENTS) <= set(ACCENTS.values())


def test_shift_jis_symbols_and_japanese() -> None:
    assert decode(b"D\xbafi \x81iclasse\x81j", accents=True) == "Défi （classe）"
    assert decode(b"\x96\xa2\x92\xe8", accents=True) == "未定"


def test_japanese_by_default() -> None:
    # Début de item.STR d'IE3 (C3) : « とれたてのおいしい[水/みず]。 »
    raw = "とれたてのおいしい[水/みず]。".encode("shift_jis")
    assert decode(raw) == "とれたてのおいしい[水/みず]。"
    assert plain(decode(raw)) == "とれたてのおいしい水。"
    assert decode(b"\xb1\xb2") == "ｱｲ"  # katakana demi-largeur


def test_stops_at_nul_and_marks_unknown_bytes() -> None:
    assert cstring(b"Lait\x00\x00junk", 0, 10) == "Lait"
    assert decode(b"a\xa5b", accents=True) == "a\\xa5b"


def test_capital_accents_of_the_3ds_game() -> None:
    assert decode(b"\xd9toffe des h\xbaros", accents=True) == "Étoffe des héros"
    assert decode(b"\xdates-vous", accents=True) == "Êtes-vous"
    assert decode(b"\xd2ge", accents=True) == "Âge"
