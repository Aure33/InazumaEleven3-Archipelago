"""Option shop_checks (research/decisions.md, C104 and D50).

A shop draws its list from the table of the items, which is always in memory but scrambled, one record at a time (C8).
While the player is in a shop's room, the client writes there, in place of the name of each good still to check, what
buying it sends; elsewhere it gives the goods their own names back. The table holds the items of the game's language
that have a name, in the order of their numbers; its place depends on the release, so the client looks for it.
"""
from __future__ import annotations

from collections.abc import Sequence

from . import other_releases, ram
from .chest_text import plain
from .shop_items import LANGUAGE_ITEM, SHOP_ITEMS

GROUPS = (3, 5, 7, 2)
"""Scrambling swaps the first and last bytes of each group of 3 bytes, then of 5, 7 and 2."""


def swap_ends(record: bytearray, group: int) -> None:
    for start in range(0, len(record) // group * group, group):
        end = start + group - 1
        record[start], record[end] = record[end], record[start]


def unscramble(record: bytes) -> bytes:
    out = bytearray((byte ^ 0xAD) >> 2 | (byte ^ 0xAD) << 6 & 0xFF for byte in record)
    for group in GROUPS:
        swap_ends(out, group)
    return bytes(out)


def scramble(record: bytes) -> bytes:
    out = bytearray(record)
    for group in reversed(GROUPS):
        swap_ends(out, group)
    return bytes((byte << 2 & 0xFF | byte >> 6) ^ 0xAD for byte in out)


FIRST_RECORD = scramble(bytes.fromhex("82c882b5").ljust(ram.ITEM_RECORD_SIZE, b"\0"))
"""Item 0, "none" in Japanese: the same in every language and release."""


def find_table(memory: bytes) -> int | None:
    """Where the table starts in `memory`, read at ram.ITEM_TABLE_AREA; None if it is not there."""
    offset = memory.find(FIRST_RECORD)
    return None if offset < 0 else ram.ITEM_TABLE_AREA + offset


def record_address(table: int, item: int, ogre: bool) -> int:
    rank = SHOP_ITEMS[item][0]
    if not ogre:  # items named in these releases only come before
        rank += sum(added < item for added in other_releases.ADDED_ITEMS)
    return table + rank * ram.ITEM_RECORD_SIZE


def name_of(record: bytes) -> bytes:
    return record[:ram.ITEM_NAME_SIZE].split(b"\0")[0]


def price_of(record: bytes) -> int:
    return int.from_bytes(record[ram.ITEM_PRICE:ram.ITEM_PRICE + 2], "little")


def renamed(record: bytes, name: bytes) -> bytes:
    """The clear `record` with another name, cut to its room."""
    return name[:ram.ITEM_NAME_SIZE - 1].ljust(ram.ITEM_NAME_SIZE, b"\0") + record[ram.ITEM_NAME_SIZE:]


def language_of(record: bytes) -> int | None:
    """0 English, 1 French, 2 German, from the clear record of LANGUAGE_ITEM, which no shop sells."""
    names: Sequence[bytes] = SHOP_ITEMS[LANGUAGE_ITEM][1]
    return names.index(name_of(record)) if name_of(record) in names else None


def offer_name(item: str, player: str) -> bytes:
    """The name a good takes: the item of the check and its player, ours too, so that an item of this game does not read
    like a normal good. The list is narrow: points lose the word "Points"."""
    return f"{plain(item).removesuffix(' Points')} ({plain(player)})".encode("ascii")
