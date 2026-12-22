"""Fichiers du jeu 3DS *Team Ogre Attacks!* (D10) : la RomFS (`ctr.py`) et l'archive `/archive_op.fa` (`level5.py`).

Dans l'archive (C7), les données du jeu gardent les noms du DS :
- par langue : `<lang>/inazuma3_ogre/data_iz/logic/…` (`item.dat`, `item.STR`, `command.dat`…) et
  `<lang>/inazuma3_ogre/data_iz/script/…` (`eve`, `evet`, `mch`, `mcht`), avec `<lang>` = `en`, `fr`, `de` ;
- communs aux langues : `inazuma3_ogre/data_iz/script/…` (`mr`, `mrobj`, `act`, `help`, `treasurebox.dat`…) ;
- `inazuma3/…` et `<lang>/inazuma3/…` : les données de Spark / Bomber (*Lightning Bolt* / *Bomb Blast*), aussi
  présentes sur la cartouche de The Ogre.

    python3 research/scripts/rom3ds.py ls [préfixe]           # fichiers de l'archive (taille, chemin)
    python3 research/scripts/rom3ds.py find "<texte>" [préfixe] # fichiers qui contiennent ce texte (ASCII)
    python3 research/scripts/rom3ds.py extract <chemin> <fichier> # copie un fichier de l'archive (hors du dépôt !)
"""
from __future__ import annotations

import sys
from functools import cached_property
from pathlib import Path
from typing import Self

from ctr import Cartridge
from level5 import ArchiveFile, b123_header_size, read_b123
from paths import RESEARCH_DIR, ROMS
from ssd import read_pack, read_raw_pack

ARCHIVE = "/archive_op.fa"
GAME = "inazuma3_ogre/data_iz"
LANGS = ("en", "fr", "de")
OTHER_RELEASES = {"bomb": ("ie3_bomb_eu.3ds", "/archive_bp.fa"), "bolt": ("ie3_bolt_eu.3ds", "/archive_sp.fa")}
"""*Bomb Blast* et *Lightning Bolt* : copie de Claude, archive. Leurs données sont dans `inazuma3/` (C91)."""
OTHER_GAME = "inazuma3/data_iz"
OTHER_PACKS = {"mr": "mr_sb", "mrobj": "mrobj_sb"}


class Game:
    """La cartouche 3DS et son archive ; `get("logic/item.dat", "en")` lit `en/inazuma3_ogre/data_iz/logic/item.dat`."""

    def __init__(self, path: Path | str = ROMS["ogre3ds"], archive: str = ARCHIVE) -> None:
        self.cart = Cartridge(path)
        self.archive = archive
        self._archive = self.cart.files()[archive]

    def close(self) -> None:
        self.cart.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    @cached_property
    def files(self) -> dict[str, ArchiveFile]:
        start = self.cart.read_file(self.archive, 0, 0x48)
        return read_b123(self.cart.read_file(self.archive, 0, b123_header_size(start)))

    def raw(self, path: str) -> bytes:
        """Un fichier de l'archive, par son chemin complet."""
        entry = self.files[path]
        return self.cart.read(self._archive.offset + entry.offset, entry.size)

    def get(self, path: str, lang: str | None = None) -> bytes:
        """Un fichier de The Ogre : `lang` = None pour les fichiers communs, sinon `en` / `fr` / `de`."""
        return self.raw(f"{lang}/{GAME}/{path}" if lang else f"{GAME}/{path}")

    def pack(self, name: str, lang: str | None = None) -> dict[int, bytes]:
        """Paquet de scripts `script/<name>.pkh` / `.pkb` (LZ10 essayé d'abord, comme `rom_find.pack`)."""
        header = self.get(f"script/{name}.pkh", lang)
        body = self.get(f"script/{name}.pkb", lang)
        try:
            return read_pack(header, body)
        except TypeError:  # « This isn't a LZ10-compressed file. »
            return read_raw_pack(header, body)


class OtherGame(Game):
    """*Bomb Blast* (`bomb`) ou *Lightning Bolt* (`bolt`), lus avec les chemins de *Team Ogre Attacks!* :
    `extract_rom_data.Rom` marche tel quel."""

    def __init__(self, release: str) -> None:
        name, archive = OTHER_RELEASES[release]
        super().__init__(RESEARCH_DIR / name, archive)

    def raw(self, path: str) -> bytes:
        path = path.replace(GAME, OTHER_GAME)
        for name, other in OTHER_PACKS.items():
            path = path.replace(f"script/{name}.pk", f"script/{other}.pk")
        return super().raw(path)


def main(argv: list[str]) -> None:
    if not argv or argv[0] not in ("ls", "find", "extract"):
        raise SystemExit(__doc__)
    with Game() as game:
        if argv[0] == "ls":
            prefix = argv[1] if len(argv) > 1 else ""
            for path, entry in game.files.items():
                if path.startswith(prefix):
                    print(f"{entry.size:11d} {path}")
        elif argv[0] == "find":
            needle = argv[1].encode("ascii")
            prefix = argv[2] if len(argv) > 2 else ""
            for path in game.files:
                if path.startswith(prefix):
                    data = game.raw(path)
                    at = data.find(needle)
                    if at >= 0:
                        print(f"{path} +0x{at:X} ({data.count(needle)} fois)")
        else:
            Path(argv[2]).write_bytes(game.raw(argv[1]))


if __name__ == "__main__":
    main(sys.argv[1:])
