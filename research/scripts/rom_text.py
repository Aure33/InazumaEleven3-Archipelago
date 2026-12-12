"""Décodage du texte des ROM d'IE3.

Deux cas :
- le jeu 3DS européen (la cible, D10) : `accents=True`, voir plus bas ;
- les ROM DS japonaises (référence, D11, C3) : texte en Shift-JIS, avec des furigana sous la forme « [漢字/かな] »
  (`plain` garde le kanji). Les octets 0xA1–0xDF sont alors des katakana demi-largeur (défaut, `accents=False`).

`accents=True` : décodage d'IE1 / IE2 (ROM européennes), valable pour le jeu 3DS européen (C9) :
texte en ASCII, avec :
- les lettres accentuées sur un octet, de 0xB1 à 0xCF : c'est le Latin-1 minuscule décalé (0xB1–0xC7 = à…ö,
  0xC8–0xCF = ø…ÿ ; le signe ÷ est sauté). Vues dans les textes : à â ç è é ê ë î ï ô ù û. Les autres codes de la
  plage sont déduits, pas encore vus ;
- les majuscules accentuées du jeu 3DS, de 0xD0 à 0xDF : Latin-1 0xC0–0xCF décalé de 0x10 (vues : 0xD2 « Â »,
  0xD9 « É », 0xDA « Ê » dans « Âge », « Étoffe », « Êtes-vous », C9). Les ROM DS d'IE1 / IE2 n'en avaient pas ;
- quelques symboles sur deux octets en Shift-JIS (ex. 0x8169 / 0x816A « （ » « ） », 0x8168 « ” »), et les textes
  restés en japonais, en Shift-JIS.
"""
from __future__ import annotations

import re

ACCENTS: dict[int, str] = ({0xB1 + i: chr(0xE0 + i) for i in range(0x17)} | {0xC8 + i: chr(0xF8 + i) for i in range(8)}
                           | {0xD0 + i: chr(0xC0 + i) for i in range(0x10)})
SEEN_ACCENTS = "àâçèéêëîïôùû"


def _is_sjis_lead(byte: int) -> bool:
    return 0x81 <= byte <= 0x9F or 0xE0 <= byte <= 0xEF


def decode(raw: bytes, accents: bool = False) -> str:
    """Décode un texte du jeu jusqu'au premier octet nul. Un octet inconnu est rendu par « \\xNN »."""
    out: list[str] = []
    i = 0
    while i < len(raw):
        byte = raw[i]
        if byte == 0:
            break
        if _is_sjis_lead(byte) and i + 1 < len(raw):
            try:
                out.append(raw[i:i + 2].decode("shift_jis"))
                i += 2
                continue
            except UnicodeDecodeError:
                pass
        if accents and byte in ACCENTS:
            out.append(ACCENTS[byte])
        elif not accents and 0xA1 <= byte <= 0xDF:
            out.append(bytes([byte]).decode("shift_jis"))
        elif byte < 0x80:
            out.append(chr(byte))
        else:
            out.append(f"\\x{byte:02x}")
        i += 1
    return "".join(out)


def cstring(data: bytes, offset: int, size: int, accents: bool = False) -> str:
    """Texte d'un champ de taille fixe (complété par des octets nuls)."""
    return decode(data[offset:offset + size], accents)


FURIGANA = re.compile(r"\[([^/\]]+)/[^\]]*\]")


def plain(text: str) -> str:
    """Retire les furigana : « [回復/かいふく] » → « 回復 » (vu dans item.STR, C3)."""
    return FURIGANA.sub(r"\1", text)
