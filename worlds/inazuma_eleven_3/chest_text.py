"""What a chest says when opened (research/decisions.md, C86): the real Archipelago item instead of the one the game had
there. The game takes its reward messages from six pointers per language; near a closed chest the client points them at
its own text, and back to the game's when the player walks away. The text lives in the room of the message about the end
of the Nintendo Network service. Each language gets its own text, so the client does not need to know which one is
played. The ROM is not modified.
"""
from __future__ import annotations

import math
import struct
import unicodedata
from collections.abc import Collection
from typing import NamedTuple

from . import ram
from .location_data import CHEST_POSITIONS, CHESTS

NEAR = 8.0
"""The text is set from this distance on, in map units: more than a second of walking before the chest can be opened."""
LINE = 34
"""Characters kept on one line of the message box."""
GROUND = 1.18
"""Height of the point the camera aims at (C30)."""

CHEST_PLACES = {data.number: (data.map, *CHEST_POSITIONS[data.number]) for data in CHESTS
                if data.number in CHEST_POSITIONS}
CHEST_CHAPTERS = {data.number: data.chapter for data in CHESTS}


class Words(NamedTuple):
    heading: str
    to: str
    """The word before the other player's name."""


WORDS = (Words("You got:", "for"), Words("Vous obtenez :", "pour"), Words("Erhalten:", "f\xfcr"))
"""In the order of ram.CHEST_TEXTS."""


def player_position(eye: bytes, view: bytes) -> tuple[float, float] | None:
    """(x, z) of the point of the ground the camera aims at, which is where the player stands; None when it aims
    nowhere (some scenes)."""
    eye_x, eye_y, eye_z = struct.unpack("<3f", eye)
    back_x, back_y, back_z = struct.unpack_from("<3f", view, 32)
    if not all(map(math.isfinite, (eye_x, eye_y, eye_z, back_x, back_y, back_z))) or abs(back_y) < 0.01:
        return None
    distance = (eye_y - GROUND) / back_y
    return round(eye_x - back_x * distance, 1), round(eye_z - back_z * distance, 1)


def chest_in_reach(map_code: str, position: tuple[float, float], opened: bytes, chapter: int,
                   chests: Collection[int]) -> int | None:
    """The nearest closed chest of `chests` on this map, there since this chapter or before, within NEAR."""
    best, nearest = None, NEAR
    for number in chests:
        if number not in CHEST_PLACES or CHEST_CHAPTERS[number] > chapter or opened[number // 8] >> (number % 8) & 1:
            continue
        room, x, z = CHEST_PLACES[number]
        distance = math.dist((x, z), position)
        if room == map_code and distance < nearest:
            best, nearest = number, distance
    return best


def plain(text: str) -> str:
    """The characters the game shows as written: ASCII, without "%" (the text goes through its formatting)."""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join("".join(c for c in ascii_text if c.isprintable() and c != "%").split())


def message(words: Words, item: str, player: str | None) -> bytes:
    """At most three lines, ending with a zero byte, never longer than the smallest room (ram.CHEST_TEXTS). `player`:
    whose item it is, when not ours."""
    item = plain(item) or "Archipelago item"
    if player is None:  # two lines for the name, cut between words when it can be
        cut = item.rfind(" ", 0, LINE + 1) if len(item) > LINE else len(item)
        cut = cut if cut > 0 else LINE
        rest = item[cut:].strip()[:LINE - 1]
        lines = [words.heading, item[:cut], *([rest] if rest else [])]
    else:
        lines = [words.heading, item[:LINE], f"{plain(words.to)} {plain(player)[:LINE - 6] or '?'}"]
    return "\n".join(lines).encode("ascii") + b"!\0"


def pointer_bytes(text: ram.ChestText, ours: bool) -> bytes:
    values = (text.buffer_pointer,) * len(text.originals) if ours else text.originals
    return struct.pack(f"<{len(values)}I", *values)
