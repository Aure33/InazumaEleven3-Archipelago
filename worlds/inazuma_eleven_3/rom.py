"""The patch file of a slot (.apie3) and the setting that points to the player's ROM.

The world does not change the game: the patch only copies the player's own ROM (after checking it is a supported
release) so that opening the patch file starts BizHawk with that ROM and the connector Lua script, and the BizHawk
Client, like the other BizHawk games (worlds/_bizhawk/context.py, _run_game). The 3DS image is about 2 GiB: the copy
takes a few seconds and the player can delete it once the multiworld is over.
"""
from __future__ import annotations

import settings
from worlds.Files import APProcedurePatch

from .items import GAME_NAME

PATCH_FILE_ENDING = ".apie3"

NCCH_OFFSET = 0x4000
"""The first partition of the cartridge image (C5)."""
PRODUCT_CODE_OFFSET = NCCH_OFFSET + 0x150
HEADER_SIZE = PRODUCT_CODE_OFFSET + 0x10
PRODUCT_CODES = {
    b"CTR-P-AXGP": "Team Ogre Attacks!",
    b"CTR-P-AXBP": "Bomb Blast",
    b"CTR-P-AXSP": "Lightning Bolt",
}
"""The three European cartridges (C16); they share one game program."""


def check_header(rom: bytes) -> None:
    """Raise if `rom` is not a supported European cartridge image (the first 0x4160 bytes are enough)."""
    if (rom[0x100:0x104] != b"NCSD" or rom[NCCH_OFFSET + 0x100:NCCH_OFFSET + 0x104] != b"NCCH"
            or bytes(rom[PRODUCT_CODE_OFFSET:PRODUCT_CODE_OFFSET + 10]) not in PRODUCT_CODES):
        raise ValueError("This is not a supported Inazuma Eleven 3 ROM: use a decrypted dump (.3ds) of the European "
                         "cartridge of Team Ogre Attacks!, Bomb Blast or Lightning Bolt.")


class InazumaEleven3Settings(settings.Group):
    class RomFile(settings.UserFilePath):
        """File name of your Inazuma Eleven 3 ROM (European 3DS release, decrypted .3ds dump)"""
        description = "Inazuma Eleven 3 ROM File"
        copy_to = "Inazuma Eleven 3 (Europe).3ds"

        @classmethod
        def validate(cls, path: str) -> None:
            with open(path, "rb") as file:
                check_header(file.read(HEADER_SIZE))

    rom_file: RomFile = RomFile(RomFile.copy_to)


class InazumaEleven3ProcedurePatch(APProcedurePatch):
    game = GAME_NAME
    hash = None  # three cartridges are accepted: the ROM is checked by its header
    patch_file_ending = PATCH_FILE_ENDING
    result_file_ending = ".3ds"
    procedure = []  # nothing to change: the result is the player's ROM

    @classmethod
    def get_source_data(cls) -> bytes:
        with open(settings.get_settings().inazuma_eleven_3_settings.rom_file, "rb") as file:
            rom = file.read()
        check_header(rom)
        return rom
