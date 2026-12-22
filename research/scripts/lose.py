"""Perd le match d'un état sauvegardé et note ce qui change (essai du DeathLink, C93 ; BizHawk de recherche ouvert).

    research/.venv/bin/python research/scripts/lose.py <état> [tours]

L'état doit être sur un écran d'avant-match. Le score 0-1 et le chrono de fin sont écrits, puis le match est lancé.
"""
from __future__ import annotations

import sys

from remote import send

FIELDS = {"step": ("72D5018", 4), "busy": ("72DEA18", 4), "scene": ("72DEA30", 4), "result": ("72D5028", 4),
          "kind": ("72D502C", 4), "mode": ("72DEA00", 4), "phase": ("72E7AE0", 1), "goals": ("72E7AE8", 2),
          "challenges_lost": ("72E7FB4", 4), "map": ("72DF008", 8)}
START, KICK, DUEL = "touch 90 220 10", "touch 160 60 8", "touch 60 220 8"
LOST = ("write 72E7AE8 00 01", "write 72E7A60 00 D2 00 00 00 D2 00 00")


def parse(output: str) -> dict:
    lines = [line for line in output.splitlines() if line.startswith("read ")][-len(FIELDS):]
    values = {}
    for name, line in zip(FIELDS, lines):
        data = bytes.fromhex(line.split(":", 1)[1])
        values[name] = (data.rstrip(b"\0").decode("latin-1") if name == "map" else tuple(data) if name == "goals"
                        else int.from_bytes(data, "little"))
    return values


def state(*orders: str) -> dict:
    return parse(send([*orders, *(f"read {address} {size}" for address, size in FIELDS.values())]))


def next_orders(now: dict, lost: bool) -> tuple[str, ...]:
    """Ordres du tour suivant : jouer le match jusqu'au bout, puis rendre la main (B : A relancerait un dialogue)."""
    if now["mode"] == 54 and not now["busy"] and now["phase"] in (0, 3):
        return START, "wait 100", *LOST
    if now["mode"] == 54 and now["phase"] in (1, 4) and not now["result"]:
        return DUEL, "wait 60", KICK, "wait 90"
    button = "B" if lost and now["mode"] == 131 else "A"
    return f"press {button} 8", "wait 50", f"press {button} 8", "wait 50"


def main(argv: list[str]) -> None:
    now = state(f"load {argv[0]}", "wait 60")
    print("chargé", now)
    lost = False
    for turn in range(int(argv[1]) if len(argv) > 1 else 60):
        after = state(*next_orders(now, lost))
        lost = lost or after["result"] == 3
        changes = {name: value for name, value in after.items() if value != now[name]}
        if changes:
            print(turn, changes, flush=True)
        now = after


if __name__ == "__main__":
    main(sys.argv[1:])
