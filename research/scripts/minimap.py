"""Repère rouge de Mark sur la petite carte de l'écran du haut (C34). Couleur exacte (255, 66, 90) ; capture 400x480,
écran du haut = y 0..239, carte = x 70..330, y 40..215."""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import walk  # noqa: E402
from paths import REMOTE_DIR  # noqa: E402

RED = (255, 66, 90)


def marker(name: str) -> tuple[float, float] | None:
    im = Image.open(REMOTE_DIR / f"{name}.png").convert("RGB")
    pts = [(x, y) for y in range(40, 215) for x in range(70, 330) if im.getpixel((x, y)) == RED]
    if not pts:
        return None
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


def where(name: str = "mm") -> tuple[float, float] | None:
    walk.remote(f"shot {name}")
    return marker(name)


def probe(frames: int = 40) -> None:
    print("start", where())
    prev = where()
    for d in walk.DIRS:
        walk.remote(walk.step(d, frames), "wait 3")
        cur = where()
        print(d, None if not (cur and prev) else (round(cur[0] - prev[0], 1), round(cur[1] - prev[1], 1)), cur)
        prev = cur



def goto(tx: float, ty: float, steps: int = 60, frames: int = 30, tol: float = 6.0, rot: float = 41.0) -> None:
    """Va vers un point de la petite carte (pad -> carte : angle carte = rot - angle du pad). Si le pas est bloqué, essaie
    les directions voisines (le décor bloque et la caméra tourne selon la zone)."""
    import math

    cur = where()
    for i in range(steps):
        if cur is None:
            print("repère perdu")
            return
        dx, dy = tx - cur[0], ty - cur[1]
        if math.hypot(dx, dy) < tol:
            print("arrivé", cur)
            return
        want = math.degrees(math.atan2(dy, dx))
        moved = False
        for off in (0, 45, -45, 90, -90, 135, -135):
            phi = rot - want + off
            px, py = math.cos(math.radians(phi)), math.sin(math.radians(phi))
            walk.remote(f"analog Circle_Pad_X={int(127*px)},Circle_Pad_Y={int(127*py)} {frames}", "wait 3")
            new = where()
            if new is None:
                continue
            d0, d1 = math.hypot(dx, dy), math.hypot(tx - new[0], ty - new[1])
            if math.hypot(new[0] - cur[0], new[1] - cur[1]) > 3 and d1 < d0 + 2:
                obs = math.degrees(math.atan2(new[1] - cur[1], new[0] - cur[0]))
                pass
                cur, moved = new, True
                break
            cur = new
        print(i, "pos", tuple(round(v) for v in cur), "rot", round(rot), "ok" if moved else "bloqué")

if __name__ == "__main__":
    if sys.argv[1:2] == ["goto"]:
        goto(float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 60)
    elif sys.argv[1:2] == ["probe"]:
        probe()
    else:
        print(where())

