"""Lieux qu'un capitaine battu ouvre (parcours « Exhibition Route », C87, C88), et ce qu'il faut pour y aller.

    research/.venv/bin/python research/scripts/captains.py    # tableau des trois versions

Le script d'un capitaine (`36…26`, joueur n° …) inscrit son équipe au parcours 1 (`0x40BE`) et ouvre des points de la carte
générale. Le capitaine attend sur la carte où le place le script d'arrivée `3502` + n° de `mapidx.dat`. Chaque version
range les capitaines autrement (C91) : le world ne sait pas laquelle est jouée, donc il demande ce que demande
chacune, et ne garde que les lieux qu'un capitaine ouvre dans toutes.
"""
from __future__ import annotations

import struct
from collections.abc import Iterable
from typing import NamedTuple

from extract_rom_data import AFTER_ENDING, Rom
from rom3ds import OTHER_RELEASES, Game, OtherGame

OP_JOIN_ROUTE = 0x40BE
"""(case, parcours, …) : inscrit une équipe à un parcours."""
PLACE_OPCODES = (0x305A, 0x307A)
"""Place un personnage (n°, …) : immobile, ou en promenade (C95)."""
CAPTAINS_ROUTE = 1
DORMITORY = "mr19"
MAP_INDEX_ROW = 12
ARRIVAL = 35_020_000
CAPTAIN_SCRIPTS = range(36_000_026, 37_000_000, 100)
CAPTAINS_CHAPTER = 2
"""Les capitaines attendent à partir de l'étape 21100 (C88)."""


class Access(NamedTuple):
    chapter: int
    region_maps: frozenset[str]


def hosts(rom: Rom) -> dict[str, set[str]]:
    """Script de capitaine (`eve36…26`) → cartes où il attend. Certains sont aussi placés au dortoir de Raimon, où se
    tiennent les joueurs de l'équipe : ce n'est pas là qu'on les défie (C88)."""
    index = rom.get("logic/mapidx.dat")
    placed: dict[int, set[str]] = {}
    for start in range(0, len(index), MAP_INDEX_ROW):
        code = index[start:start + 8].split(b"\0")[0].decode("latin-1")
        arrival = ARRIVAL + struct.unpack_from("<H", index, start + 8)[0]
        if arrival in rom.eve:
            if code.startswith(DORMITORY):
                continue
            for ins in rom.script_texts(arrival)[0]:
                if ins.opcode in PLACE_OPCODES and ins.args:
                    placed.setdefault(ins.args[0], set()).add(code)
    return {f"eve{number}": placed.get((number - 36_000_000) // 100, set())
            for number in sorted(rom.eve.keys() & set(CAPTAIN_SCRIPTS))
            if any(ins.opcode == OP_JOIN_ROUTE and ins.args[1:2] == (CAPTAINS_ROUTE,)
                   for ins in rom.script_texts(number)[0])}


def access(code: str, requirements: dict[str, str], chapters: dict[str, int], captains: dict[str, set[str]],
           seen: tuple[str, ...] = ()) -> Access | None:
    """Ce qu'il faut pour aller sur la carte `code`, capitaines compris ; None si elle ne s'ouvre pas avant la fin. Un
    lieu derrière un capitaine compte un chapitre de plus que lui (D41)."""
    if code in seen:
        return None
    needed = requirements.get(code, "")
    if not needed:
        chapter = chapters.get(code)
        return Access(chapter, frozenset()) if chapter is not None and chapter < AFTER_ENDING else None
    parts = needed.split(", ")
    if not all(part in captains for part in parts):
        return Access(1, frozenset(parts)) if not any(part.startswith("eve") for part in parts) else None
    ways = [access(host, requirements, chapters, captains, (*seen, code)) for part in parts for host in captains[part]]
    if not ways or None in ways:
        return None
    return Access(max(CAPTAINS_CHAPTER, *(way.chapter for way in ways)) + 1,
                  frozenset().union(*(way.region_maps for way in ways)))


def behind_captains(rom: Rom) -> dict[str, Access]:
    """Carte ouverte par un capitaine → ce qu'il faut pour l'atteindre dans cette version."""
    captains = hosts(rom)
    chapters = {code: chapter for code, (chapter, _) in rom.graph_chapters.items()}
    found = {code: access(code, rom.region_requirements, chapters, captains)
             for code, needed in rom.region_requirements.items() if set(needed.split(", ")) <= captains.keys()}
    return {code: way for code, way in found.items() if way is not None}


def in_every_release(releases: Iterable[dict[str, Access]]) -> dict[str, Access]:
    first, *others = releases
    return {code: Access(max(found[code].chapter for found in (first, *others)),
                         frozenset().union(*(found[code].region_maps for found in (first, *others))))
            for code in first if all(code in found for found in others)}


def all_releases(ogre: Rom) -> dict[str, Access]:
    found = [behind_captains(ogre)]
    for release in OTHER_RELEASES:
        with OtherGame(release) as game:
            found.append(behind_captains(Rom(game)))
    return in_every_release(found)


def main() -> None:
    with Game() as game:
        rom = Rom(game)
        for code, way in sorted(all_releases(rom).items()):
            print(code, rom.map_names.get(code, ""), f"ch. {way.chapter}", ", ".join(sorted(way.region_maps)) or "–")


if __name__ == "__main__":
    main()
