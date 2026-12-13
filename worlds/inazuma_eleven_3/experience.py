"""Option exp_multiplier (research/decisions.md, C36): the game's "gain experience" routine copies the gain with one
instruction (`mov r4, r2`) before adding it. The client replaces it in memory with one that also multiplies, and the
game then gives the experience and the levels itself. The ROM is not modified; a reboot puts the original back.
"""
from __future__ import annotations

import struct

EXP_WORDS: dict[int, int] = {
    100: 0xE1A04002,  # mov r4, r2 (the game's own instruction)
    125: 0xE0824122,  # add r4, r2, r2, lsr #2
    150: 0xE08240A2,  # add r4, r2, r2, lsr #1
    200: 0xE1A04082,  # lsl r4, r2, #1
    300: 0xE0824082,  # add r4, r2, r2, lsl #1
    400: 0xE1A04102,  # lsl r4, r2, #2
    500: 0xE0824102,  # add r4, r2, r2, lsl #2
}
"""Experience in percent -> ARM instruction."""


def exp_word(percent: int) -> bytes:
    return struct.pack("<I", EXP_WORDS[percent])


def needs_patch(current: bytes, percent: int) -> bool:
    """Is `current` one of our instructions (the original included) but not the wanted one? Anything else is left
    alone: the memory does not hold the code we know."""
    return current != exp_word(percent) and current in {exp_word(known) for known in EXP_WORDS}
