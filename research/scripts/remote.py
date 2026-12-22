"""Envoie des ordres à la télécommande BizHawk (remote.lua) et affiche le compte rendu.

Exemples :
    python3 research/scripts/remote.py "load 2" "wait 30" "shot ecran"
    python3 research/scripts/remote.py "press A 5" "wait 60" "dump apres_A"
Les captures arrivent dans REMOTE_DIR/<nom>.png, les photos mémoire dans DUMP_DIR/<nom>.bin.
"""
from __future__ import annotations

import fcntl
import sys
import tempfile
import time
from pathlib import Path

from paths import REMOTE_DIR

TIMEOUT_S = 180
POLL_S = 0.03
LOCK = Path(tempfile.gettempdir()) / "ie3_remote.lock"
"""Un seul ordre à la fois : deux programmes écriraient sinon dans le même cmd.txt, et l'un attendrait sans fin."""


def send(orders: list[str]) -> str:
    with LOCK.open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _send(orders)


def _send(orders: list[str]) -> str:
    REMOTE_DIR.mkdir(parents=True, exist_ok=True)
    command_id = str(time.time_ns())
    temporary = REMOTE_DIR / "cmd.tmp"
    temporary.write_text("id " + command_id + "\n" + "\n".join(orders) + "\n", encoding="utf-8")
    temporary.replace(REMOTE_DIR / "cmd.txt")
    done = REMOTE_DIR / "done.txt"
    deadline = time.monotonic() + TIMEOUT_S
    while time.monotonic() < deadline:
        if done.exists():
            try:
                text = done.read_text(encoding="utf-8", errors="replace")
            except OSError:  # BizHawk écrit done.txt au même instant (Errno 61 vu le 2026-11-28) : on relit plus tard
                time.sleep(POLL_S)
                continue
            if text.startswith("id " + command_id + "\n"):
                try:
                    (REMOTE_DIR / "cmd.txt").unlink(missing_ok=True)
                except PermissionError:  # BizHawk relit le fichier au même instant : l'ordre suivant l'écrasera
                    pass
                return text.split("\n", 1)[1]
        time.sleep(POLL_S)
    raise TimeoutError("Pas de réponse de BizHawk : le script remote.lua tourne-t-il, émulation non en pause ?")


if __name__ == "__main__":
    print(send(sys.argv[1:]), end="")
