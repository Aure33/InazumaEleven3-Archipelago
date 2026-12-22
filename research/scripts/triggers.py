"""Déclencheurs de l'histoire, lus dans les scripts de chapitre `eve3101…` (decisions.md, C52).

Le script du chapitre C (`eve31000000 + C × 10000`) est une suite de fonctions (`0x3001 (n, type)`). Chacune commence
par sa condition : la carte (`0x7011` suivi du texte `mrXXyYY`) et l'étape (variable 65541 : `0x7003` égale, `0x7006`
et `0x7005` bornes, argument de gauche comparé à celui de droite). Les fonctions de type 4119 font apparaître les personnages (`0x305a` ou `0x308c (id, 1, x, y, z)`, en
virgule fixe / 4096) ; les autres lancent une scène (appel d'une fonction locale `0x20xx` avec son numéro) quand on parle à l'un des personnages de la
liste (type 4116) ou quand on entre dans une zone (type 4118).

    research/.venv/bin/python research/scripts/triggers.py 10500        # ce qui attend le joueur à l'étape 10500
    research/.venv/bin/python research/scripts/triggers.py 10500 mr07b03
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field

import ssd
from rom3ds import Game

STORY_STEP = 65541
OP_FUNCTION, OP_MAP, OP_ID = 0x3001, 0x7011, 0x7003
OP_SPAWNS = (0x305A, 0x308C)
COMPARE = {0x7003: "=", 0x7005: "<", 0x7006: "<="}
"""(a, b) : a == b, a < b (hypothèse : borne haute d'une plage) ou a <= b."""
LOCAL_OPS = range(0x2000, 0x2100)
"""Fonctions locales d'un script : leur numéro change d'un script à l'autre. Celle qui reçoit un n° de scène la
lance."""
EVENTS = range(32_000_000, 33_000_000)
TALK, ZONE, SPAWN = 4116, 4118, 4119


@dataclass
class Function:
    number: int
    kind: int
    maps: list[str] = field(default_factory=list)
    steps: list[tuple[str, int]] = field(default_factory=list)
    """(comparaison, valeur) sur l'étape de l'histoire ; toutes doivent être vraies."""
    people: list[int] = field(default_factory=list)
    spawns: dict[int, tuple[float, float, float]] = field(default_factory=dict)
    events: list[int] = field(default_factory=list)

    def holds(self, step: int) -> bool:
        checks = {"=": step.__eq__, "<": step.__lt__, "<=": step.__le__, ">": step.__gt__, ">=": step.__ge__}
        return bool(self.steps) and all(checks[compare](value) is True for compare, value in self.steps)


def functions(code: list[ssd.Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> list[Function]:
    """Les fonctions d'un script de chapitre."""
    out: list[Function] = []
    for ins in code:
        if ins.opcode == OP_FUNCTION:
            out.append(Function(ins.args[0] if ins.args else -1, ins.args[1] if len(ins.args) > 1 else -1))
            continue
        if not out:
            continue
        current = out[-1]
        if ins.opcode == OP_MAP:
            current.maps += [raw.decode("latin-1") for _, raw in sorted(texts.get(ins.number, []))]
        elif ins.opcode in COMPARE and STORY_STEP in ins.args and len(ins.args) == 2:
            first, second = ins.args
            compare = COMPARE[ins.opcode]
            if first == STORY_STEP:
                current.steps.append((compare, second))
            else:  # (valeur, variable) : la comparaison est retournée
                current.steps.append(({"<": ">", "<=": ">=", "=": "="}[compare], first))
        elif ins.opcode == OP_ID and len(ins.args) == 2:
            current.people.append(ins.args[1])
        elif ins.opcode in OP_SPAWNS and len(ins.args) >= 5:
            current.spawns[ins.args[0]] = tuple(round(value / 4096, 2) for value in ins.args[2:5])
        elif ins.opcode in LOCAL_OPS:
            current.events += [value for value in ins.args if value in EVENTS and value not in current.events]
    return out


def chapter_functions(chapter: int, game: Game | None = None) -> list[Function]:
    data = (game or Game()).pack("eve", "en")[31_000_000 + chapter * 10_000]
    code, start = ssd.parse(data)
    return functions(code, ssd.text_records(data, start))


@dataclass
class Target:
    map: str
    kind: int
    person: int
    position: tuple[float, float, float] | None
    events: list[int]


def targets(found: list[Function], step: int, map_code: str | None = None) -> list[Target]:
    """Les personnes (ou zones) qui lancent une scène à cette étape, avec leur position quand le script la donne."""
    active = [function for function in found if function.holds(step)]
    spawns: dict[tuple[str, int], tuple[float, float, float]] = {}
    for function in active:
        if function.kind == SPAWN:
            for map_name in function.maps:
                spawns.update({(map_name, person): spot for person, spot in function.spawns.items()})
    out = []
    for function in active:
        for map_name in function.maps:
            if not function.events or (map_code and map_name != map_code):
                continue
            for person in function.people or [-1]:
                out.append(Target(map_name, function.kind, person, spawns.get((map_name, person)), function.events))
    return out


def main(argv: list[str]) -> None:
    step = int(argv[0])
    kinds = {TALK: "parler", ZONE: "zone", SPAWN: "à l'arrivée"}
    for target in targets(chapter_functions(step // 10_000 or 1), step, argv[1] if len(argv) > 1 else None):
        spot = f"x {target.position[0]:6.1f}, z {target.position[2]:6.1f}" if target.position else "position ?"
        print(f"{target.map}  {kinds.get(target.kind, target.kind):>6}  {target.person:5}  {spot}  → {target.events}")


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit(__doc__)
    main(sys.argv[1:])
