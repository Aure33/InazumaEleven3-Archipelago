"""Memory addresses of Inazuma Eleven 3 (European 3DS releases), read by the client in BizHawk's 3DS core (Encore).

Every address is an offset in the core's "FCRAM" domain (research/ram_map.md, research/decisions.md D15). They are the
same in English and French and in the three releases, which share one game program (C16, C27).
"""
from typing import NamedTuple

FCRAM = "FCRAM"

CODE_START = 0x7AA1000
"""Where the game's .text section (loaded at 0x00100000) sits in FCRAM (C12)."""
CODE_SIGNATURE = bytes.fromhex("070000ebc20000eb")
"""The first 8 bytes of the game's code (two ARM branch instructions), the same in the three releases."""
VERSION_INSTRUCTION = CODE_START + 0x128
"""`mov r0, #n`: 5 Team Ogre Attacks!, 4 Bomb Blast, 3 Lightning Bolt (C16)."""
RELEASES = {5: "Team Ogre Attacks!", 4: "Bomb Blast", 3: "Lightning Bolt"}

STORY_STEP = 0x72D5018
"""u32, script variable 65541: chapter x 10 000 + step (C25)."""
AFTER_STORY_QUEST = 0x72D50D0
"""u32, script variable 65587, kept in the save: the steps done of the quest in the future after the story (C90)."""
TEAM_OGRE_BEATEN = 16
"""Its bit set once Team Ogre is beaten at the end of that quest, and by nothing else."""
MATCH_RESULT = 0x72D5028
"""u32, script variable 65545: 0 until the match ends, then 1 (won) or 3 (not won), written by the game's own match
scripts and kept for a few seconds. Nothing is written when the defeat ends the game (C92, C93)."""
RESULT_NOT_WON = 3
MATCH_KIND = 0x72D502C
"""u32, script variable 65546: 1 on the map, 3 in a match, 4 in a friendly match (C93)."""
KIND_CHALLENGE = 2
"""Its value in a random challenge, and in the scenes shown by the match engine, where nothing is played (C94)."""
CURRENT_MAP = 0x72DF008
"""8 bytes: the map code ("mr88b41") and a zero; empty on the title screen (C13)."""
OPENED_CHESTS = 0x72DEA40
"""1 bit per chest: chest n is bit n % 8 of byte n // 8 (C26)."""
OPENED_CHESTS_SIZE = 128
RECEIVED_ITEMS_COUNTER = 0x72DEABE
"""u16 kept in the save: the bits of chests 1008-1023, which no map places (C26, D26)."""
GAME_MODE = 0x72DEA00
"""u32, what the game shows: 131 the map, 54 a match, 0 on the title screen (C92)."""
MODE_MATCH = 54
SCREEN_CHANGE = 0x72DEA04
"""u32: read by the scene manager at its step 5 (SCENE_CHANGE_STEP); 1 asks for the title screen (C93)."""
SCENE_CHANGE_STEP = 5
SCENE_BUSY = 0x72DEA18
"""u32: 1 during a scene or a dialogue, 0 when the player has control (C26)."""
SCENE_STEP = 0x72DEA30
"""u32: the step of the running scene, 0 when the player has control (C26)."""
INVENTORY = 0x72E7B10
"""1 byte per item: the quantity of item n is at INVENTORY + n (C26)."""
INVENTORY_SIZE = 1024
PRESTIGE_POINTS = 0x72E7F30
FRIENDSHIP_POINTS = 0x72E7F34
"""u32 each (C26)."""
EXP_GAIN_CODE = 0x6FD9F2C
"""The instruction of the "gain experience" routine that copies the gain (module ina_main3ogre.cro, loaded at FCRAM
0x6FCE000, offset 0xBF2C; C36). Replaced by the option exp_multiplier (experience.py)."""
MATCH_TIME = 0x72E7A60
"""u32, 30 per second, then a copy (C46)."""
MATCH_PHASE = 0x72E7AE0
"""u8: 0 before the match, 1 first half, 2 its end (or the end of a short match), 3 before the second half, 4 second
half, 5 its end. It stays after the match (C46)."""
PHASE_FIRST_HALF, PHASE_BREAK, PHASE_BEFORE_SECOND_HALF, PHASE_SECOND_HALF, PHASE_OVER = 1, 2, 3, 4, 5
MATCH_GOALS = 0x72E7AE8
"""2 bytes: our goals, then theirs (C46, C75)."""
CHALLENGE_LOSSES = 0x72E7FB4
CHALLENGE_WINS = 0x72E7FB0
"""u32, kept in the save: challenges (mini-matches) won, the story's included. Played, lost and fled are at -4, +4 and
+8 (C84)."""
ROSTER = 0x72E81CC
"""1 bit per player who joined the team, kept in the save: bit i is player record i of unitbase.dat, the same records in
the three releases (C85)."""
ROSTER_SIZE = 323
COMPETITION_ROUTE = 0x72E8718
"""The competition routes, one after the other: one u16 per place, wins << 5 | best grade (4 B, 8 A, 12 S), kept in the
save (C81, C82). The client reads the first three: Extra, Exhibition and Mystery (C88)."""
COMPETITION_ROUTE_SIZE = 0x58
COMPETITION_ROUTES = 3
CAMERA_EYE = 0x7B18
CAMERA_VIEW = 0xE504
"""3 floats, and a 3 x 4 matrix of floats: the camera follows the player, whose own position has no fixed address (C30)."""


class ChestText(NamedTuple):
    """The reward messages of one language: move manual, formation card, battle card, prestige points, friendship points,
    any other item (C86)."""
    pointers: int
    """Address of the six pointers."""
    originals: tuple[int, ...]
    buffer: int
    """Room for our text: a message about the Nintendo Network service, which no longer exists."""
    buffer_pointer: int
    """The same place as the game sees it."""
    buffer_size: int


CHEST_TEXTS = (
    ChestText(0x78C4F94, (0x295882, 0x29568C, 0x295670, 0x29622C, 0x296248, 0x296036), 0x7A91171, 0x299171, 316),
    ChestText(0x78C5D18, (0x2A492E, 0x294FA0, 0x294FDB, 0x294DC2, 0x29523E, 0x2A4971), 0x7A92BF6, 0x29ABF6, 179),
    ChestText(0x78C6A9C, (0x2A4994, 0x2A49AB, 0x2A49D5, 0x295C05, 0x295C1D, 0x295C6F), 0x7A94C94, 0x29CC94, 166),
)
"""English, French, German: all three are always in memory."""
ITEM_TABLE_AREA, ITEM_TABLE_AREA_SIZE = 0x12A0000, 0x20000
"""Where to look for the start of the table of the items: 0x12B3400 in Team Ogre Attacks!, 0x12B2280 in the two other
releases (C104)."""
ITEM_RECORD_SIZE = 44
"""One record once unscrambled: the name, then numbers (C8, C44)."""
ITEM_NAME_SIZE = 29
"""Room of the name, its final zero included."""
ITEM_PRICE = 32
"""u16 in the record."""
ITEM_CAP = 99
POINTS_CAP = 999_999
