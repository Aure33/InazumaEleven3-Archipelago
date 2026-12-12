"""Repère rouge de Mark sur la petite carte de l'écran du haut (C34). Couleur exacte (255, 66, 90) ; capture 400x480,
écran du haut = y 0..239, carte = x 70..330, y 40..215."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import walk
from paths import REMOTE_DIR

RED = (255, 66, 90)


def marker(name: str) -> tuple[float, float] | None:
    im = Image.open(REMOTE_DIR / f"{name}.png").convert("RGB")
    pts = [(x, y) for y in range(40, 215) for x in range(70, 330) if im.getpixel((x, y)) == RED]
    if not pts:
        return None
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


offset = [0.0, 0.0]  # défilement cumulé de la carte : monde = écran - offset
_last: list = []


def _map(name: str) -> np.ndarray:
    im = Image.open(REMOTE_DIR / f"{name}.png").convert("L").crop((71, 41, 329, 214))
    return np.asarray(im, dtype=float)


def scroll(prev: np.ndarray, cur: np.ndarray) -> tuple[int, int]:
    """Déplacement (dx, dy) du décor de la carte entre deux captures (corrélation de phase des contours)."""
    fa, fb = (np.fft.fft2(np.abs(np.diff(a, axis=0, append=0)) + np.abs(np.diff(a, axis=1, append=0))) for a in (prev, cur))
    r = fb * np.conj(fa)
    corr = np.fft.ifft2(r / (np.abs(r) + 1e-9)).real
    y, x = np.unravel_index(int(corr.argmax()), corr.shape)
    h, w = corr.shape
    return int(x if x <= w // 2 else x - w), int(y if y <= h // 2 else y - h)


def track(name: str) -> None:
    """Ajoute à `offset` le défilement depuis la capture précédente."""
    cur = _map(name)
    if _last:
        dx, dy = scroll(_last[0], cur)
        offset[0] += dx
        offset[1] += dy
    _last[:] = [cur]


def where(name: str = "mm") -> tuple[float, float] | None:
    """Place de Mark dans le « monde » de la carte (le défilement est retiré)."""
    walk.remote(f"shot {name}")
    track(name)
    m = marker(name)
    return None if m is None else (m[0] - offset[0], m[1] - offset[1])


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

