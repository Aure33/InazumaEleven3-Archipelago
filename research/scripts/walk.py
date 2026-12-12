"""Marche de Mark pilotée par la position de la caméra (C30 : œil de la caméra à FCRAM 0x7B18 / 0x7B1C / 0x7B20, floats).

La position exacte de Mark n'a pas d'adresse stable ; la caméra le suit à distance fixe, elle sert de repère. Chaque pas =
un appui sur le pad pendant N images, puis lecture de l'œil.

    research/.venv/bin/python research/scripts/walk.py probe        # 8 directions depuis la position actuelle
"""
from __future__ import annotations

import re
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
PY = sys.executable
EYE = "7B18"
DIRS = {"N": (0, 127), "NE": (90, 90), "E": (127, 0), "SE": (90, -90), "S": (0, -127), "SW": (-90, -90),
        "W": (-127, 0), "NW": (-90, 90)}


def remote(*orders: str) -> list[str]:
    out = subprocess.run([PY, str(HERE / "remote.py"), *orders], capture_output=True, text=True, check=True).stdout
    return out.splitlines()


def parse_eye(lines: list[str]) -> list[tuple[float, float, float]]:
    eyes = []
    for line in lines:
        m = re.match(r"read 7B18 : (.*)", line)
        if m:
            raw = bytes(int(b, 16) for b in m.group(1).split())
            eyes.append(struct.unpack("<3f", raw))
    return eyes


def step(direction: str, frames: int) -> str:
    x, y = DIRS[direction]
    return f"analog Circle_Pad_X={x},Circle_Pad_Y={y} {frames}"


def probe(frames: int = 40) -> None:
    orders = ["read 7B18 12"]
    for name in DIRS:
        orders += [step(name, frames), "wait 3", "read 7B18 12"]
    eyes = parse_eye(remote(*orders))
    prev = eyes[0]
    print("start", tuple(round(v, 2) for v in prev))
    for name, eye in zip(DIRS, eyes[1:]):
        print(name, tuple(round(a - b, 2) for a, b in zip(eye, prev)))
        prev = eye


if __name__ == "__main__":
    if sys.argv[1:2] == ["probe"]:
        probe()


def read_u32(lines: list[str], addr: str) -> int | None:
    for line in lines:
        m = re.match(rf"read {addr} : (.*)", line)
        if m:
            return int.from_bytes(bytes(int(b, 16) for b in m.group(1).split()), "little")
    return None


def explore(steps: int, frames: int = 30, seed: int = 1) -> None:
    """Marche au hasard vers les cases de la caméra les moins visitées, jusqu'à ce que l'étape de l'histoire (FCRAM
    0x72D5018) ou la scène (0x72DEA18) change."""
    import random
    rng = random.Random(seed)
    visits: dict[tuple[int, int], int] = {}
    cell = 1.2
    lines = remote("wait 5", "read 7B18 12", "read 72D5018 4", "read 72DEA18 4")
    eye = parse_eye(lines)[0]
    step0, scene0 = read_u32(lines, "72D5018"), read_u32(lines, "72DEA18")
    models = {d: (0.0, 0.0) for d in DIRS}
    cur = eye
    prev_sc = scene0
    for n in range(steps):
        def key(p):
            return int(p[0] // cell), int(p[2] // cell)
        visits[key(cur)] = visits.get(key(cur), 0) + 1
        best, best_score = None, None
        for d, (dx, dz) in models.items():
            guess = (cur[0] + (dx or 2.0 * (DIRS[d][0] + DIRS[d][1]) / 254), 0, cur[2] + (dz or 2.0 * (DIRS[d][0] - DIRS[d][1]) / 254))
            score = visits.get(key(guess), 0) + rng.random() * 1.5
            if best_score is None or score < best_score:
                best, best_score = d, score
        lines = remote(step(best, frames), "wait 12", "read 7B18 12", "read 72D5018 4", "read 72DEA18 4")
        new = parse_eye(lines)[0]
        models[best] = (new[0] - cur[0], new[2] - cur[2]) if abs(new[0] - cur[0]) + abs(new[2] - cur[2]) > 0.05 else (0.0, 0.0)
        cur = new
        s, sc = read_u32(lines, "72D5018"), read_u32(lines, "72DEA18")
        if n % 10 == 0:
            print(n, best, tuple(round(v, 1) for v in cur), s, sc, flush=True)
        if s != step0:
            print("CHANGE", n, s, sc, tuple(round(v, 1) for v in cur))
            return
        if cur[1] < 14.0:
            print("DESCENDU", n, tuple(round(v, 1) for v in cur))
            return
        if sc and not prev_sc:  # dialogue : A tenu 12 images ferme une bulle ; l'indicateur reste à 1 après (constat)
            print("scène", n, tuple(round(v, 1) for v in cur), flush=True)
            for dx in (-1, 0, 1):  # zone de dialogue : on l'évite ensuite
                for dz in (-1, 0, 1):
                    k = (key(cur)[0] + dx, key(cur)[1] + dz)
                    visits[k] = visits.get(k, 0) + 60
            for _ in range(6):
                lines = remote("press A 12", "wait 40", "read 72D5018 4")
                s = read_u32(lines, "72D5018")
                if s != step0:
                    print("CHANGE", n, s)
                    return
        prev_sc = sc
    print("fin sans changement", len(visits), "cases")


if __name__ == "__main__" and sys.argv[1:2] == ["explore"]:
    explore(int(sys.argv[2]) if len(sys.argv) > 2 else 100)


def goto(tx: float, tz: float, steps: int = 80, frames: int = 25, tol: float = 2.0) -> None:
    """Va vers (tx, tz) dans le repère de l'œil de la caméra : direction du pad la plus proche, une autre au hasard si
    Mark est bloqué. Le pad N (0, 127) déplace l'œil de (+0.7, -0.7), E de (+0.4, +0.9) : mesuré par `probe`."""
    import math
    import random
    rng = random.Random(3)
    world = {"N": (0.71, -0.70), "NE": (1.0, -0.03), "E": (0.4, 0.92), "SE": (0.0, 0.5), "S": (0.0, -0.1),
             "SW": (-0.9, -0.1), "W": (-0.7, -0.7), "NW": (-0.03, -0.5)}
    lines = remote("wait 3", "read 7B18 12")
    cur = parse_eye(lines)[0]
    stuck = 0
    for n in range(steps):
        dx, dz = tx - cur[0], tz - cur[2]
        if math.hypot(dx, dz) < tol:
            print("arrivé", n, cur)
            return
        names = sorted(DIRS, key=lambda d: -(world[d][0] * dx + world[d][1] * dz) / (math.hypot(*world[d]) or 1))
        pick = names[0] if stuck < 2 else rng.choice(names[:4])
        lines = remote(step(pick, frames), "wait 10", "read 7B18 12", "read 72D5018 4")
        new = parse_eye(lines)[0]
        moved = math.hypot(new[0] - cur[0], new[2] - cur[2])
        stuck = stuck + 1 if moved < 0.3 else 0
        if n % 5 == 0:
            print(n, pick, tuple(round(v, 1) for v in new), read_u32(lines, "72D5018"), flush=True)
        cur = new
    print("pas arrivé", cur)


if __name__ == "__main__" and sys.argv[1:2] == ["goto"]:
    goto(float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 80)
