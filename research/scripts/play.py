"""Joue l'histoire avec la télécommande (BizHawk de recherche ouvert) : marcher jusqu'à un personnage, lui parler,
faire défiler la scène. Les cibles viennent de `triggers.py` (scripts de chapitre).

    research/.venv/bin/python research/scripts/play.py state            # étape, carte, position, scène
    research/.venv/bin/python research/scripts/play.py go <x> <z>       # marcher (contourne les obstacles)
    research/.venv/bin/python research/scripts/play.py talk <x> <z>     # aller parler à un personnage
    research/.venv/bin/python research/scripts/play.py scene [n]        # A jusqu'à la fin de la scène (capture « play »)
    research/.venv/bin/python research/scripts/play.py win              # match : gagner sur l'écran d'avant-match
    research/.venv/bin/python research/scripts/play.py winfull          # match complet (deux mi-temps)
    research/.venv/bin/python research/scripts/play.py travel <carte>   # rejoindre une carte par les sorties et portes
    research/.venv/bin/python research/scripts/play.py auto [secondes]  # parler aux personnages attendus, étape après
                                                                        # étape ; s'arrête quand il faut décider

La marche suit un chemin A* sur une grille : un pas qui n'avance pas ferme le passage, et le chemin est recalculé.
Gagner un match = écrire notre score avant le coup d'envoi (C46) : réservé à la recherche.
"""
from __future__ import annotations

import heapq
import math
import struct
import sys
import time
from collections import deque
from functools import cache

import triggers
import walk
from paths import REMOTE_DIR
from remote import send

STEP_ADDRESS, MAP_ADDRESS, BUSY, EYE, VIEW = "72D5018", "72DF008", "72DEA18", walk.EYE, walk.VIEW
OUR_SCORE = "72E7AE8"
PHASE = "72E7AE0"
"""Phase du match : 0 sur l'écran d'avant-match, 2 après un match (C46)."""
CELL = 1.6


def call(*orders: str) -> list[str]:
    lines = send(list(orders)).splitlines()
    errors = [line for line in lines if line.startswith("ERREUR")]
    if errors:
        raise RuntimeError(errors[0])
    return lines


def parse_state(lines: list[str]) -> dict:
    view = struct.unpack("<12f", walk.read_bytes(lines, VIEW))
    return {"step": int.from_bytes(walk.read_bytes(lines, STEP_ADDRESS), "little"),
            "map": walk.read_bytes(lines, MAP_ADDRESS).split(b"\0")[0].decode("latin-1"),
            "busy": walk.read_bytes(lines, BUSY)[0] != 0,
            "pos": walk.position(lines), "right": (view[0], view[2]), "forward": (-view[8], -view[10])}


READS = (f"read {STEP_ADDRESS} 4", f"read {MAP_ADDRESS} 8", f"read {BUSY} 4", f"read {EYE} 12", f"read {VIEW} 48")


def state(*before: str) -> dict:
    return parse_state(call(*before, *READS))


def pad_toward(now: dict, dx: float, dz: float) -> tuple[int, int]:
    """Position du Circle Pad pour avancer de (dx, dz), d'après les axes de la caméra."""
    def axis(vector: tuple[float, float]) -> float:
        length = math.hypot(*vector) or 1.0
        return (dx * vector[0] + dz * vector[1]) / length
    x, y = axis(now["right"]), axis(now["forward"])
    scale = 127 / (max(abs(x), abs(y)) or 1.0)
    return round(x * scale), round(y * scale)


def push(now: dict, dx: float, dz: float, frames: int) -> dict:
    x, y = pad_toward(now, dx, dz)
    return state(f"analog Circle_Pad_X={x},Circle_Pad_Y={y} {frames}", "wait 8")


def path(start: tuple[int, int], goal: tuple[int, int], closed: set, reach: float) -> list[tuple[int, int]]:
    """A* sur la grille (8 voisins), sans les passages fermés ; s'arrête à `reach` cases du but."""
    def estimate(cell: tuple[int, int]) -> float:
        return math.hypot(goal[0] - cell[0], goal[1] - cell[1])
    queue, came, cost = [(estimate(start), start)], {start: None}, {start: 0.0}
    while queue:
        _, cell = heapq.heappop(queue)
        if estimate(cell) <= reach:
            out = []
            while cell is not None:
                out.append(cell)
                cell = came[cell]
            return out[::-1]
        if cost[cell] > 120:
            continue
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            near = (cell[0] + dx, cell[1] + dz)
            if (cell, near) in closed:
                continue
            new = cost[cell] + math.hypot(dx, dz)
            if new < cost.get(near, 1e9):
                cost[near], came[near] = new, cell
                heapq.heappush(queue, (new + estimate(near), near))
    return []


NUDGES = ("Right", "Down", "Left", "Up")
"""Croix directionnelle, pour se décoincer : contre un poteau ou un passant, le Circle Pad peut ne plus rien faire."""


def go(x: float, z: float, reach: float = 1.0, moves: int = 90, verbose: bool = False) -> dict:
    """Marche jusqu'à moins de `reach` unités de (x, z). S'arrête si une scène commence ou si la carte change."""
    now = state()
    origin, start_map = now["pos"], now["map"]

    def cell(point: tuple[float, float]) -> tuple[int, int]:
        return round((point[0] - origin[0]) / CELL), round((point[1] - origin[1]) / CELL)

    closed: set = set()
    stuck, nudges = 0, 0
    for number in range(moves):
        position = now["pos"]
        if now["busy"] or now["map"] != start_map or math.hypot(x - position[0], z - position[1]) <= reach:
            return now
        here, goal = cell(position), cell((x, z))
        route = path(here, goal, closed, max(reach / CELL, 0.7))
        if len(route) < 2:
            if here == goal or not closed:
                target = (x, z)
                wanted = here
            else:
                closed.clear()
                continue
        else:
            wanted = route[min(2, len(route) - 1)]
            target = (origin[0] + wanted[0] * CELL, origin[1] + wanted[1] * CELL)
        dx, dz = target[0] - position[0], target[1] - position[1]
        frames = max(6, min(30, int(math.hypot(dx, dz) * 9)))
        new = push(now, dx, dz, frames)
        moved = math.hypot(new["pos"][0] - position[0], new["pos"][1] - position[1])
        if verbose:
            print(number, "->", tuple(round(v, 1) for v in new["pos"]), "vers", tuple(round(v, 1) for v in target))
        if moved < 0.25 and before_match():  # un match de rue a coupé la marche
            if not flee():
                return new
        elif moved < 0.25 and len(route) >= 2:
            closed.add((here, route[1]))
        stuck = stuck + 1 if moved < 0.25 else 0
        if stuck >= 4 and not new["busy"]:
            new = state(f"press {NUDGES[nudges % len(NUDGES)]} 40", "wait 10")
            stuck, nudges = 0, nudges + 1
        now = new
    return now


def talk(x: float, z: float) -> bool:
    """Va près de (x, z), se tourne et appuie sur A, de plusieurs côtés. Vrai si une scène commence."""
    now = go(x, z, reach=2.2)
    start_map = now["map"]
    for offset in ((0, 0), (0, 2.0), (2.0, 0), (-2.0, 0), (0, -2.0)):
        if offset != (0, 0):
            now = go(x + offset[0], z + offset[1], reach=0.8, moves=25)
        if now["busy"] or now["map"] != start_map:
            return True
        dx, dz = x - now["pos"][0], z - now["pos"][1]
        now = push(now, dx, dz, 4)
        now = state("press A 10", "wait 60")
        if now["busy"]:
            return True
    return False


def scene(presses: int = 60) -> dict:
    """Appuie sur A tant qu'une scène est en cours, jusqu'à 3 lectures libres de suite. Jamais de A hors d'une scène :
    à côté d'un personnage, il relancerait la conversation."""
    idle, used = 0, 0
    now = state()
    while idle < 3 and used < presses:
        if now["busy"]:
            idle, used = 0, used + 1
            now = state("press A 8", "wait 80")
        else:
            idle += 1
            now = state("wait 60")
    call("shot play")
    return now


BANNER = (255, 173, 74)
"""Trait orange sous « Win conditions », en haut de l'écran d'avant-match (capture 400 × 480, ligne 28)."""


def before_match() -> bool:
    from PIL import Image
    call("shot match")
    image = Image.open(REMOTE_DIR / "match.png").convert("RGB")
    return all(image.getpixel((x, 28)) == BANNER for x in (40, 120, 200))


def flee() -> bool:
    """Match de rue : « Run away » (à gauche, absent d'un match de l'histoire). Vrai si on y a échappé."""
    for _ in range(3):  # l'appui est parfois ignoré pendant l'animation d'entrée du match
        call("touch 20 218 10", "wait 100", "press A 8", "wait 300", "press A 8", "wait 100")
        if not before_match():
            return True
        call("wait 300")
    return False


def win() -> None:
    """Écran d'avant-match : Start, coup d'envoi, puis notre score à 1 et le chrono à la fin (900 s) : « You won! »
    quelle que soit la condition de victoire (C46, C49). Ensuite, ferme l'écran des points."""
    call("touch 89 222 12", "wait 1500", f"write {OUR_SCORE} 01", "wait 60", "touch 160 60 8", "wait 300",
         f"write {OUR_SCORE} 01", "write 72E7A60 70 69 00 00", "write 72E7A64 70 69 00 00", "touch 260 218 10",
         "wait 900", "shot play")
    for _ in range(8):  # écran des points
        call("wait 200", "press A 8")


HALF = "E8 D2 00 00"
"""Fin d'une mi-temps d'un match complet : 30 minutes = 54 000 trentièmes de seconde."""


def phase() -> int:
    return walk.read_bytes(call(f"read {PHASE} 1"), PHASE)[0]


def win_full(tries: int = 60) -> bool:
    """Match complet (deux mi-temps), depuis « Sortez votre stylet ! » ou l'écran « Start » : passe les écrans, marque
    par écriture, met le chrono à la fin de chaque mi-temps. Vrai quand le match est fini (phase 5)."""
    for _ in range(tries):
        now = phase()
        if now == 5:
            return True
        if now in (1, 4):  # en jeu : finir la mi-temps, puis répondre à un duel éventuel
            # à gauche : « Continue » après un but, ou un choix de duel (à droite, ce serait « Menu »)
            call(f"write {OUR_SCORE} 05", f"write 72E7A60 {HALF}", f"write 72E7A64 {HALF}", "wait 200",
                 "touch 90 220 10", "wait 300")
        else:  # avant le match ou à la mi-temps : écran du stylet, équipes (« Next »), Start, coup d'envoi
            call("press B 8", "wait 100", "touch 160 120 10", "wait 100", "press A 8", "wait 150", "touch 290 220 10", "wait 200",
                 "touch 90 220 20", "wait 300", "touch 160 60 8", "wait 200")
    return False


MAIN_MAP_LINK = 10
"""0x4021 (10, n°, …) : le passage d'une carte vers la carte générale (« Go to the main map? »)."""
SPOTS = {"mr07b03": (148, 110), "mr02b08": (208, 135), "mr02b05": (65, 108), "mr02b04": (32, 224),
         "mr02b15": (36, 32), "mr20b05": (248, 62), "mr20b01": (240, 197),
         "mr20b04": (93, 108), "mr20b06": (43, 193), "mr02b02": (285, 189),
         "mr01b07": (125, 92), "mr21b04": (215, 180), "mr21b02": (100, 123), "mr21b03": (273, 76), "mr21b05": (43, 55), "mr21b01": (73, 224), "mr26b01": (93, 203), "mr31b06": (130, 195), "mr22b02": (241, 152),
         "mr23b01": (165, 176), "mr25b01": (223, 195), "mr24b04": (159, 55),
         "mr27b02": (68, 182), "mr28b01": (80, 172), "mr33b08": (195, 170),
         "mr32i01": (148, 73)}
"""Lieux des cartes générales (stylet). Inazuma : Raimon, Shopping Area, Mark’s Street, River Bank, Hidden Hill
(visible à partir de l'étape 20800), la tour (vue à 40700), l’hôpital (41100) ; Tokyo : Fédération de football, aéroport, stade FF (étape 21850)."""


ISLAND = {"central": (147, 122), "camp japonais": (160, 183), "camp anglais": (228, 143), "camp argentin": (215, 100), "camp italien": (80, 150), "camp américain": (92, 93), "île Peacock": (37, 43),
          "camp brésilien": (180, 55), "Côte-Victoire": (152, 15), "île de la Tortue": (270, 45), "île Condor": (38, 202)}
"""Liocott : points des quartiers sur la carte de l'île (stylet)."""


def page(map_code: str) -> str:
    """Carte générale d'une carte : « tokyo » (mr20…), un quartier de Liocott (mr21… à mr25…) ou « inazuma »."""
    areas = {"mr20": "tokyo", "mr21": "central", "mr22": "camp japonais", "mr23": "camp anglais", "mr24": "camp italien", "mr25": "camp argentin", "mr26": "camp américain", "mr31": "île Peacock",
             "mr27": "camp brésilien", "mr28": "Côte-Victoire", "mr33": "île de la Tortue", "mr32": "île Condor"}
    return areas.get(map_code[:4], "inazuma")


def turn_page(to: str) -> None:
    """D'une carte générale à l'autre : icône du Japon (stylet puis A), puis le curseur au Circle Pad (le stylet seul
    ne choisit pas toujours) et A."""
    if to in ISLAND:  # d'un quartier de Liocott à l'autre : icône de l'île, puis le quartier
        x, y = ISLAND[to]
        call("touch 265 224 10", "wait 100", "press A 10", "wait 400", f"touch {x} {y} 10", "wait 100", "press A 10",
             "wait 600")
        return
    pad = "Circle_Pad_X=-100,Circle_Pad_Y=-60 20" if to == "tokyo" else "Circle_Pad_Y=127 10"
    call("touch 265 224 10", "wait 100", "press A 10", "wait 400", f"analog {pad}", "wait 40", "press A 10",
         "wait 400")


@cache
def main_map_exits() -> dict[str, list[tuple[float, float]]]:
    import extract_rom_data as data
    from rom3ds import Game
    rom = data.Rom(Game())
    out: dict[str, list[tuple[float, float]]] = {}
    for code_name, script in rom.map_scripts.items():
        box = None
        for ins in script[0]:
            if ins.opcode == walk.OP_BOX:
                box = (ins.args[1] / 4096, ins.args[3] / 4096)
            elif (ins.opcode == data.OP_LINK and len(ins.args) == 4 and ins.args[0] == MAIN_MAP_LINK
                  and box is not None):
                out.setdefault(code_name, []).append(box)
    return out


BUS_STEP = 21_850
"""À partir de cette étape, le passage vers la carte générale propose aussi le bus de l’équipe (vu à 21850)."""


DEAD_EXITS = {("mr01b07", (23.5, 5.0)), ("mr22b02", (8.840087890625, -17.080078125)), ("mr22b02", (35.5, -17.080078125))}
"""Passages vers la carte générale que le pilote ne sait pas atteindre (la grille latérale de l'hôpital)."""


def by_main_map(goal: str) -> bool:
    """Rejoint la carte générale puis le lieu d'où `goal` se rejoint à pied."""
    spot = next((point for place, point in SPOTS.items() if route(place, goal) is not None), None)
    now = state()
    exits = main_map_exits()
    leaving = min((name for name in exits if route(now["map"], name) is not None),
                  key=lambda name: len(route(now["map"], name)), default=None)
    if spot is None or leaving is None:
        return False
    if now["map"] != leaving:
        travel(leaving)
    here = state()["pos"]
    usable = [e for e in exits[leaving] if (leaving, e) not in DEAD_EXITS]
    nearest = sorted(usable, key=lambda spot_: math.dist(spot_, here))
    if not any(ask_main_map(exit_spot) for exit_spot in nearest):
        return False
    # « Go to the main map? » (Yes) ; à partir du chapitre 3, « Map / Bus / Back » : Map est plus haut
    call(f"touch 258 {88 if now['step'] >= BUS_STEP else 115} 10", "wait 400")
    target = next(place for place, point in SPOTS.items() if point == spot)
    if page(target) != page(leaving):
        turn_page(page(target))
    call(f"touch {spot[0]} {spot[1]} 10", "wait 100", "press A 10", "wait 400", "shot play")
    return True


APPROACHES = {"mr07b03": (0.0, 19.0), "mr01b07": (0.0, 19.0), "mr22b02": (26.4, -2.3)}
"""Point à rejoindre avant un passage vers la carte générale : en biais, le poteau du portail de Raimon bloque ; au
camp japonais, le chemin direct depuis la sortie du dortoir repasse par sa porte est (C74)."""


def ask_main_map(exit_spot: tuple[float, float]) -> bool:
    """Marche sur le passage jusqu'à la question « Go to the main map? ». Fuit les matchs de rue en route."""
    x, z = exit_spot
    for _ in range(6):
        approach = APPROACHES.get(state()["map"])
        if approach:
            go(*approach, reach=0.5, moves=60)
        now = go(x, z, reach=0.3, moves=60)
        for offset in (None, (0, 3), (0, -3), (3, 0), (-3, 0)):
            if now["busy"]:
                break
            # d'abord droit sur le passage (la marche peut s'arrêter juste avant), puis de côté
            dx, dz = offset or (x - now["pos"][0], z - now["pos"][1])
            now = push(now, dx, dz, 30 if offset is None else 15)
        if not now["busy"]:
            continue
        call("wait 400")  # un match de rue commence par un écran noir
        if before_match():
            flee()
            continue
        return True
    return False


EXTRA_LINKS = [("mr22b02", ("mr22i03", "porte", 21.6, -14.5))]
"""Portes que la lecture des scripts ne donne pas, vues en jeu (dortoir japonais de Liocott)."""


WAYPOINTS = {("mr22b02", "mr22i03"): [(33.0, -2.5), (25.0, -3.0), (21.6, -7.0)],
             ("mr22i03", "mr22b02"): [(13.0, -3.0), (9.0, -3.0), (7.0, 2.0), (2.0, 5.0), (1.0, 9.0)]}
"""Points à passer avant un passage : tout droit, le chemin vers le dortoir japonais sort sur la carte générale, et celui qui en sort bute sur un
mur."""


@cache
def links() -> dict[str, list[tuple[str, str, float, float]]]:
    """Carte → [(carte d'arrivée, "sortie" ou "porte", x, z)] : sorties 0x4027 (position dans la commande, virgule
    fixe) et portes 0x4021 à 24 arguments (position dans la boîte 0x4020 qui précède)."""
    import extract_rom_data as data
    from rom3ds import Game
    rom = data.Rom(Game())
    out: dict[str, list[tuple[str, str, float, float]]] = {}
    for code_name, (code, texts) in ((name, script[:2]) for name, script in rom.map_scripts.items()):
        box = None
        for ins in code:
            if ins.opcode == walk.OP_BOX:
                box = (ins.args[1] / 4096, ins.args[3] / 4096)
                continue
            found = [raw.decode("latin-1") for _, raw in texts.get(ins.number, [])]
            target = next((name for name in found if data.MAP_CODE.fullmatch(name)), None)
            if target and ins.opcode == data.OP_EXIT:
                out.setdefault(code_name, []).append((target, "sortie", ins.args[0] / 4096, ins.args[2] / 4096))
            elif target and ins.opcode == data.OP_LINK and len(ins.args) == data.DOOR_ARGS and box:
                out.setdefault(code_name, []).append((target, "porte", box[0], box[1]))
    for code_name, link in EXTRA_LINKS:
        out.setdefault(code_name, []).append(link)
    return out


ZONE_LINK = 1
"""0x4021 (1, n°, …) : la zone n° d'une carte ; sa position est dans la boîte 0x4020 qui précède."""


@cache
def zones() -> dict[tuple[str, int], tuple[float, float]]:
    import extract_rom_data as data
    from rom3ds import Game
    rom = data.Rom(Game())
    out: dict[tuple[str, int], tuple[float, float]] = {}
    for code_name, script in rom.map_scripts.items():
        box = None
        for ins in script[0]:
            if ins.opcode == walk.OP_BOX:
                box = (ins.args[1] / 4096, ins.args[3] / 4096)
            elif ins.opcode == data.OP_LINK and len(ins.args) == 4 and ins.args[0] == ZONE_LINK and box is not None:
                out.setdefault((code_name, ins.args[1]), box)
    return out


CROSSING = ((0, 0), (0, 2.5), (0, -3), (0, 2.5), (-3, 0), (3, 0))
"""Autour du centre d'une zone : elle se déclenche quand on la traverse, pas toujours quand on s'y arrête."""


def cross(x: float, z: float) -> dict:
    now = state()
    for dx, dz in CROSSING:
        now = go(x + dx, z + dz, reach=0.5, moves=40)
        if now["busy"]:
            break
    return now


def route(start: str, goal: str) -> list[tuple[str, str, float, float]] | None:
    """Les passages à prendre, du plus court chemin en nombre de cartes."""
    queue, seen = deque([(start, [])]), {start}
    while queue:
        here, taken = queue.popleft()
        if here == goal:
            return taken
        for link in links().get(here, []):
            if link[0] not in seen:
                seen.add(link[0])
                queue.append((link[0], [*taken, link]))
    return None


def travel(goal: str) -> dict:
    now = state()
    if route(now["map"], goal) is None and not by_main_map(goal):
        return now
    now = state()
    for _ in range(12):
        hops = route(now["map"], goal)
        if not hops or now["busy"]:
            break
        _target, kind, x, z = hops[0]
        before = now["map"]
        for point in WAYPOINTS.get((before, _target), []):
            go(*point, reach=1.0, moves=60)
        now = go(x, z, reach=0.4 if kind == "sortie" else 2.0)
        if kind == "porte" and now["map"] == before and not now["busy"]:
            talk(x, z)
        for offset in ((0, 0), (0, -5), (0, 5), (-5, 0), (5, 0)):
            now = state()
            if now["map"] != before or now["busy"]:
                break
            now = push(now, x + offset[0] - now["pos"][0], z + offset[1] - now["pos"][1], 20)
        now = state("wait 120")
        if now["map"] == before:
            if not before_match() or not flee():  # un match de rue fui : on reprend le même passage
                break
            now = state()
    return now


def side(event: int) -> bool:
    """Scène annexe d'un chapitre : bavardages (320x8…, 320x9…), conversations et matchs libres, zones interdites."""
    return 32_000_000 <= event < 32_100_000 and event // 1000 % 10 >= 8


def auto(seconds: float = 480) -> str:
    """Parle aux personnages que le script du chapitre attend, tant que l'histoire avance. Renvoie la raison de
    l'arrêt."""
    start, tried, found, chapter = time.monotonic(), {}, [], 0
    while time.monotonic() - start < seconds:
        now = state()
        if before_match():
            if flee():
                print("match de rue évité", flush=True)
            else:
                print("match de l'histoire gagné par écriture du score", flush=True)
                win()
            continue
        if now["busy"]:
            now = scene(120)
            if now["busy"] and not before_match():
                return "scène qui ne finit pas (match, question…) : voir la capture « play »"
            continue
        step = now["step"]
        if step // 10_000 != chapter:
            chapter = step // 10_000
            found = triggers.chapter_functions(chapter or 1)
        # les scènes annexes ne font pas avancer l’histoire ; les autres se font dans l’ordre
        wanted = [t for t in triggers.targets(found, step)
                  if any(not side(event) for event in t.events)
                  and not (t.kind == triggers.SPAWN and max(t.events) - 32_000_000 < step)  # scène d'arrivée d'un pas déjà passé
                  and (t.kind == triggers.SPAWN or (t.kind == triggers.TALK and t.position)
                       or (t.kind == triggers.ZONE and (t.map, t.person) in zones()))
                  and tried.get((step, t.person, t.map), 0) < 3]
        if not wanted:
            return f"plus de scène connue à l'étape {step}"
        first = min(min(t.events) for t in wanted)
        wanted = [t for t in wanted if min(t.events) == first]
        here = [t for t in wanted if t.map == now["map"] and t.kind == triggers.TALK]
        zone = next((t for t in wanted if t.map == now["map"] and t.kind == triggers.ZONE), None)
        if zone and not here:
            now = cross(*zones()[(zone.map, zone.person)])
            if before_match():
                continue
            now = scene(150)
            key = (step, zone.person, zone.map)
            tried[key] = tried.get(key, 0) + (3 if now["step"] != step else 1)
            print(f"{step} {zone.map} zone {zone.person} → {zone.events} ; étape {now['step']}", flush=True)
            continue
        if not here:
            goal = wanted[0].map
            if travel(goal)["map"] != goal:
                if before_match():  # un match de rue a coupé le trajet : il est traité au tour suivant
                    continue
                key = (step, wanted[0].person, goal)
                tried[key] = tried.get(key, 0) + 1
                if tried[key] >= 3:
                    return f"étape {step} : aller à {goal} (scène {first})"
            elif wanted[0].kind == triggers.SPAWN:
                tried[(step, wanted[0].person, goal)] = 3
            continue
        best = min(here, key=lambda t: (tried.get((step, t.person, t.map), 0),
                                        math.hypot(t.position[0] - now["pos"][0], t.position[2] - now["pos"][1])))
        started = talk(best.position[0], best.position[2])
        if before_match():  # un match de rue, pas la conversation voulue
            continue
        now = scene(150)
        key = (step, best.person, best.map)
        tried[key] = tried.get(key, 0) + (3 if started and not now["busy"] else 1)
        print(f"{step} {best.map} {best.person} → {best.events} {'vu' if started else 'manqué'} ; "
              f"étape {now['step']}", flush=True)
    return "temps écoulé"


def show(now: dict) -> None:
    print(f"étape {now['step']}, carte {now['map']}, position ({now['pos'][0]:.1f}, {now['pos'][1]:.1f}), "
          f"{'scène' if now['busy'] else 'contrôle'}")


def main(argv: list[str]) -> None:
    command, args = argv[0], argv[1:]
    if command == "state":
        show(state())
    elif command == "go":
        show(go(float(args[0]), float(args[1]), verbose=True))
    elif command == "talk":
        print("scène" if talk(float(args[0]), float(args[1])) else "personne")
        show(state())
    elif command == "scene":
        show(scene(int(args[0]) if args else 40))
    elif command == "win":
        win()
    elif command == "winfull":
        print("match fini" if win_full() else "match pas fini : voir la capture « play »")
        call("shot play")
    elif command == "travel":
        show(travel(args[0]))
    elif command == "auto":
        print("arrêt :", auto(float(args[0]) if args else 480))
        show(state("shot play"))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit(__doc__)
    main(sys.argv[1:])
