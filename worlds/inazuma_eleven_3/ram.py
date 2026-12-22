"""Memory addresses of Inazuma Eleven 3 (European 3DS releases), read by the client in BizHawk's 3DS core (Encore).

Every address is an offset in the core's "FCRAM" domain (research/ram_map.md, research/decisions.md D15). They are the
same in English and French and in the three releases, which share one game program (C16, C27).
"""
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
CURRENT_MAP = 0x72DF008
"""8 bytes: the map code ("mr88b41") and a zero; empty on the title screen (C13)."""
OPENED_CHESTS = 0x72DEA40
"""1 bit per chest: chest n is bit n % 8 of byte n // 8 (C26)."""
OPENED_CHESTS_SIZE = 128
RECEIVED_ITEMS_COUNTER = 0x72DEABE
"""u16 kept in the save: the bits of chests 1008-1023, which no map places (C26, D26)."""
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
CHALLENGE_WINS = 0x72E7FB0
"""u32, kept in the save: challenges (mini-matches) won, the story's included. Played, lost and fled are at -4, +4 and
+8 (C84)."""
ROSTER = 0x72E81CC
"""1 bit per player who joined the team, kept in the save: bit i is player record i of unitbase.dat, the same records in
the three releases (C85)."""
ROSTER_SIZE = 323
COMPETITION_ROUTE = 0x72E8718
"""The Extra Competition Route: one u16 per place, wins << 5 | best grade (4 B, 8 A, 12 S). 0x58 bytes per route,
kept in the save (C81, C82)."""
COMPETITION_ROUTE_SIZE = 68
ITEM_CAP = 99
POINTS_CAP = 999_999
