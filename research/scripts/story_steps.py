"""Déroulé de l'histoire de *Team Ogre Attacks!* : écrit research/story_flow.md (issue #8, C24).

    research/.venv/bin/python research/scripts/story_steps.py          # écrit research/story_flow.md
    research/.venv/bin/python research/scripts/story_steps.py --check  # vérifie qu'il est à jour

Repris de `story_steps.py` d'IE2. Les scènes de l'histoire (`eve32CCxxxx`, et `3250…` / `3251…` propres à The Ogre)
sont prises dans l'ordre de `DEBUG_SCRIPT_LIST.txt`. Chaque scène règle l'étape suivante (variable 65541), lance des
matchs (`0x4046`, fiche de `games.dat`), pose des drapeaux (`0x4054`), donne des objets (`0x404B`) et enchaîne d'autres
scènes (`0x4047 (2, n)`), souvent par des fonctions locales `0x20xx` dont le n° change d'un script à l'autre : on suit
leurs paramètres (IE2 C26). Seuls des noms et des nombres vont dans story_flow.md.
"""
from __future__ import annotations

import struct
import sys
from collections import defaultdict
from dataclasses import dataclass

from extract_rom_data import (
    AFTER_ENDING,
    CHAPTERS,
    REPO,
    STORY_STEP,
    Rom,
    chapter_label,
    is_debug,
    numbered_chapter,
    table,
)
from rom3ds import Game
from ssd import Instruction

OUT = REPO / "research" / "story_flow.md"
OP_FUNCTION = 0x3001
GAME_SIZE = 48  # games.dat : fiches de 48 octets, u16 n° 0 = équipe adverse (C24)
ROLES = {  # commande → (opcode, arguments fixes avant la valeur)
    "step": (0x7001, (STORY_STEP,)),
    "flag": (0x4054, (1,)),
    "match": (0x4046, ()),
    "scene": (0x4047, (2,)),
    "gift": (0x404B, ()),
}
STORY_MATCHES = range(1, 30)
TEAM_OGRE_MATCHES = (21, 27)
"""Fiches contre Team Ogre (équipe 29) : 27 dans `eve32080380` (ch. 8), 21 dans `eve32112400` (ch. 11, après la fin)."""
"""Fiches de games.dat lancées par l'histoire : 1–4 sélections, 5–9 qualifications d'Asie, 10 et plus : tournoi
mondial (à confirmer en jeu)."""


def function_bodies(code: list[Instruction]) -> list[tuple[Instruction | None, list[Instruction]]]:
    """(en-tête 0x3001 ou None pour le début, instructions) de chaque fonction d'un script."""
    out: list[tuple[Instruction | None, list[Instruction]]] = [(None, [])]
    for ins in code:
        if ins.opcode == OP_FUNCTION:
            out.append((ins, []))
        else:
            out[-1][1].append(ins)
    return out


def direct_role(ins: Instruction) -> tuple[str, int, int] | None:
    """(rôle, type, valeur) si l'instruction est une commande de ROLES."""
    for role, (opcode, fixed) in ROLES.items():
        k = len(fixed)
        if ins.opcode == opcode and ins.args[:k] == fixed and len(ins.args) > k:
            if role == "flag" and (len(ins.args) != 3 or ins.args[1] != ins.args[2]):
                continue
            return role, ins.types[k], ins.args[k]
    return None


def local_roles(code: list[Instruction]) -> dict[int, set[tuple[str, int]]]:
    """Fonction locale (opcode 0x20xx) → (rôle, position du paramètre), en suivant les appels entre fonctions."""
    functions = {head.args[1]: (head.args[2:], body) for head, body in function_bodies(code)
                 if head and len(head.args) >= 2 and 0x2000 <= head.args[1] < 0x2100}
    roles: dict[int, set[tuple[str, int]]] = {op: set() for op in functions}
    changed = True
    while changed:
        changed = False
        for op, (params, body) in functions.items():
            for ins in body:
                found = set()
                direct = direct_role(ins)
                if direct and direct[1] == 5 and direct[2] in params:
                    found.add((direct[0], params.index(direct[2])))
                for role, position in roles.get(ins.opcode, ()):
                    if position < len(ins.args) and ins.types[position] == 5 and ins.args[position] in params:
                        found.add((role, params.index(ins.args[position])))
                if not found <= roles[op]:
                    roles[op] |= found
                    changed = True
    return roles


def role_calls(body: list[Instruction], roles: dict[int, set[tuple[str, int]]]) -> list[tuple[str, int]]:
    """(rôle, valeur constante) des commandes de ROLES, directement ou par une fonction locale, dans l'ordre."""
    out = []
    for ins in body:
        direct = direct_role(ins)
        if direct and direct[1] == 1:
            out.append((direct[0], direct[2]))
        for role, position in sorted(roles.get(ins.opcode, ())):
            if position < len(ins.args) and ins.types[position] == 1:
                out.append((role, ins.args[position]))
    return out


@dataclass
class Scene:
    number: int
    chapter: int
    steps: list[int]
    matches: list[int]
    flags: list[int]
    gifts: list[int]
    scenes: list[int]


def read_scene(number: int, chapter: int, code: list[Instruction], texts: dict[int, list[tuple[int, bytes]]]) -> Scene:
    calls: dict[str, list[int]] = defaultdict(list)
    roles = local_roles(code)
    for _, body in function_bodies(code):
        if not is_debug(body, texts):
            for role, value in role_calls(body, roles):
                if role == "gift" or value not in calls[role]:
                    calls[role].append(value)
    return Scene(number, chapter, calls["step"], calls["match"], calls["flag"], calls["gift"],
                 [s for s in calls["scene"] if s != number])


def step_after(scene: Scene, by_number: dict[int, Scene]) -> int | None:
    """Étape réglée après une scène : par elle-même, sinon par la plus proche des scènes qu'elle appelle."""
    queue, seen = [scene], {scene.number}
    while queue:
        current = queue.pop(0)
        if current.steps:
            return max(current.steps)
        for number in current.scenes:
            if number in by_number and number not in seen:
                seen.add(number)
                queue.append(by_number[number])
    return None


def read_opponents(data: bytes) -> dict[int, int]:
    """N° de fiche de games.dat → n° de l'équipe adverse (fiches non vides)."""
    out = {}
    for k in range(len(data) // GAME_SIZE):
        team = struct.unpack_from("<H", data, k * GAME_SIZE)[0]
        if team:
            out[k] = team
    return out


def flag_label(flag: int) -> str:
    if 1 <= flag <= 10:
        return f"région {flag}"
    if 211 <= flag <= 224:
        return f"région {flag - 200}"
    return f"drapeau {flag}"


class Story:
    def __init__(self, rom: Rom) -> None:
        self.rom = rom
        listed = [(n, chapter) for n, chapter in rom.scenes.items() if n in rom.eve and not str(n).startswith("39")]
        extra = [(n, numbered_chapter(n)) for n in sorted(rom.eve)
                 if n not in rom.scenes and numbered_chapter(n) is not None]
        self.unlisted = [n for n, _ in extra]
        self.scenes = [read_scene(n, chapter, *rom.script_texts(n))
                       for n, chapter in sorted(listed + extra, key=lambda pair: (pair[1], pair[0] not in rom.scenes))]
        self.missing = [n for n in rom.scenes if n not in rom.eve]
        opponents = read_opponents(rom.get("logic/games.dat"))
        self.opponents = {n: rom.teams["en"].get(team, str(team)) for n, team in opponents.items()}

    def match_label(self, number: int) -> str:
        return f"{number} {self.opponents.get(number, '?')}"

    def item_label(self, item: int) -> str:
        entry = self.rom.items["en"].get(item)
        return entry.name if entry else f"? ({item})"

    def finishes(self, scene: Scene) -> int | None:
        """Chapitre que la scène termine : elle règle l'étape (chapitre suivant) × 10 000."""
        for step in scene.steps:
            if step % 10_000 == 0 and step // 10_000 == scene.chapter + 1:
                return scene.chapter
        return None

    def milestones(self) -> list[tuple[object, ...]]:
        rows = []
        for scene in self.scenes:
            story = [m for m in scene.matches if m in STORY_MATCHES]
            finished = self.finishes(scene)
            if story or finished is not None:
                rows.append((chapter_label(scene.chapter), f"`{scene.number}`",
                             ", ".join(self.match_label(m) for m in story),
                             " / ".join(map(str, scene.steps)), "" if finished is None else str(finished)))
        return rows

    def scene_rows(self) -> list[tuple[object, ...]]:
        rows = []
        for scene in self.scenes:
            if not (scene.matches or scene.flags or scene.gifts or scene.steps):
                continue
            rows.append((chapter_label(scene.chapter), f"`{scene.number}`", " / ".join(map(str, scene.steps)),
                         ", ".join(self.match_label(m) for m in scene.matches),
                         ", ".join(flag_label(f) for f in scene.flags),
                         ", ".join(self.item_label(i) for i in scene.gifts),
                         ", ".join(f"`{s}`" for s in scene.scenes)))
        return rows

    def gifts(self) -> list[tuple[object, ...]]:
        return [(chapter_label(scene.chapter), f"`{scene.number}`", ", ".join(self.item_label(i) for i in scene.gifts))
                for scene in self.scenes if scene.gifts]


def build_markdown(story: Story) -> str:
    gifts = story.gifts()
    count = sum(len(scene.gifts) for scene in story.scenes)
    lines = [
        "# Déroulé de l'histoire (généré)",
        "",
        ("Produit par `research/scripts/story_steps.py` depuis *Team Ogre Attacks!* (anglais). **Lecture de la ROM, rien "
        "n'est encore vérifié en jeu** (#9). Constats : C24 de [decisions.md](decisions.md)."),
        "",
        (f"- **Étape** = variable {STORY_STEP} (chapitre × 10 000 + étape), comme IE2. Ordre des scènes : "
        "`DEBUG_SCRIPT_LIST.txt` ; les scènes `3250…` / `3251…` de The Ogre prennent le chapitre de la scène qui les "
        "précède (avant la 1re : chapitre 1, étapes 10xxx, C25) ; « prologue » = scènes `3212…` (étapes 120xxx)."),
        ("- **Matchs** : n° de fiche de `games.dat` et équipe adverse. Une scène lance souvent deux fois le même match "
        "(le match et sa reprise après une défaite, hypothèse d'IE2)."),
        "- **Drapeaux** : région de la carte générale (Japon 1–10, Liocott 200 + n°, voir `rom_names.md`).",
        f"- Scènes de la liste absentes de la ROM : {', '.join(f'`{n}`' for n in story.missing) or 'aucune'}.",
        (f"- {len(story.unlisted)} scènes `32CC…` absentes de la liste, datées par leur numéro et placées à la fin de "
        "leur chapitre (leur ordre réel est inconnu)."),
        f"- Chapitres : prologue, 1 à {CHAPTERS}, puis {AFTER_ENDING} (une scène : après la fin).",
        "",
        "## Jalons",
        "",
        "Scènes qui lancent un match de l'histoire (fiches 1–29) ou finissent un chapitre.",
        "",
        *table(["Chapitre", "Scène", "Matchs de l'histoire", "Étape suivante", "Finit le chapitre"], story.milestones()),
        "",
        f"## Dons de l'histoire ({count} dons dans {len(gifts)} scènes)",
        "",
        *table(["Chapitre", "Scène", "Objets donnés"], gifts),
        "",
        "## Toutes les scènes",
        "",
        *table(["Chapitre", "Scène", "Étape suivante", "Matchs", "Drapeaux", "Dons", "Enchaîne"], story.scene_rows()),
        "",
    ]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str]) -> None:
    with Game() as game:
        content = build_markdown(Story(Rom(game)))
    if argv[:1] == ["--check"]:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != content:
            raise SystemExit(f"{OUT} n'est pas à jour : relancer story_steps.py")
        print("à jour")
    else:
        OUT.write_text(content, encoding="utf-8")
        print(f"écrit {OUT} ({content.count(chr(10))} lignes)")


if __name__ == "__main__":
    main(sys.argv[1:])
