"""Compare des photos de la mémoire prises par la télécommande (ordre « dump <nom> » de remote.lua, ou état de
sauvegarde fait à la main : photo « manuel_NN »). Repris de l'outil d'Attack of the Saiyans.

Jeu 3DS (D10) : photos du domaine « FCRAM » du cœur Encore ; offset affiché = offset dans la FCRAM.
ROM DS de référence (D11) : photos de « Main RAM » (4 Mio) ; offset Main RAM et adresse DS (0x02000000 + offset).
La forme est choisie d'après la taille de la photo.

Exemples (dossier des photos côté Windows) :
    D=/mnt/c/Users/aurej/archipelago/ie3_research/dumps
    python3 research/scripts/ram_diff.py list $D
    python3 research/scripts/ram_diff.py find $D/01.bin "Mark"
    python3 research/scripts/ram_diff.py find $D/01.bin 4253 --hex
    # Drapeaux : bits passés de 0 à 1 entre photo[i] et photo[i+1] et stables partout ailleurs
    python3 research/scripts/ram_diff.py flags $D/02.bin $D/03.bin $D/04.bin
    # Octets changés entre A et B, sauf ceux qui changent aussi entre les photos de bruit
    python3 research/scripts/ram_diff.py diff $D/02.bin $D/03.bin --noise $D/03.bin $D/04.bin
    # Valeur d'une adresse sur plusieurs photos
    python3 research/scripts/ram_diff.py value 0x1A2B3C 2 $D/*.bin
    # Offsets où une valeur (u8, u16 ou u32) vaut A sur la 1re photo, B sur la 2e… (ex. argent 1200 puis 1150)
    python3 research/scripts/ram_diff.py track 2 1200 1150 --dumps $D/avant.bin $D/apres.bin
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

DS_BASE = 0x02000000
DS_MAIN_RAM = 4 * 1024 * 1024
_ds = False


def load(path: str) -> bytes:
    global _ds
    data = Path(path).read_bytes()
    _ds = len(data) <= DS_MAIN_RAM
    return data


def array(path: str) -> np.ndarray:
    return np.frombuffer(load(path), dtype=np.uint8)


def where(offset: int) -> str:
    return f"0x{offset:06X} (DS 0x{DS_BASE + offset:08X})" if _ds else f"FCRAM 0x{offset:07X}"


def cmd_list(args: argparse.Namespace) -> None:
    for path in sorted(Path(args.folder).glob("*.bin"), key=lambda p: p.stat().st_mtime):
        print(f"{path.name:35s} {path.stat().st_size} octets")


def cmd_find(args: argparse.Namespace) -> None:
    data = load(args.dump)
    pattern = bytes.fromhex(args.pattern) if args.hex else args.pattern.encode("latin-1")
    start, hits = 0, 0
    while (position := data.find(pattern, start)) != -1 and hits < 50:
        print(where(position))
        start, hits = position + 1, hits + 1
    if hits == 0:
        print("Introuvable.")


def cmd_flags(args: argparse.Namespace) -> None:
    dumps = [array(path) for path in args.dumps]
    size = min(len(d) for d in dumps)
    dumps = [d[:size] for d in dumps]
    for step in range(len(dumps) - 1):
        # Le bit doit valoir 0 sur toutes les photos d'avant et 1 sur toutes celles d'après.
        zero_before = np.bitwise_and.reduce([~d for d in dumps[:step + 1]])
        one_after = np.bitwise_and.reduce(dumps[step + 1:])
        stable = zero_before & one_after
        found = [(int(offset), bit) for offset in np.flatnonzero(stable)[:args.limit * 8]
                 for bit in range(8) if stable[offset] >> bit & 1]
        print(f"\n{Path(args.dumps[step]).name} -> {Path(args.dumps[step + 1]).name} : {len(found)} bit(s) (au plus "
              f"{args.limit} affichés)")
        for offset, bit in found[:args.limit]:
            print(f"  {where(offset)} bit {bit}  (octet 0x{dumps[step][offset]:02X} -> 0x{dumps[step + 1][offset]:02X})")


def cmd_diff(args: argparse.Namespace) -> None:
    a, b = array(args.a), array(args.b)
    size = min(len(a), len(b))
    changed = a[:size] != b[:size]
    for first, second in zip(args.noise[::2], args.noise[1::2]):
        x, y = array(first), array(second)
        common = min(size, len(x), len(y))
        changed[:common] &= x[:common] == y[:common]
    offsets = np.flatnonzero(changed)
    print(f"{len(offsets)} octet(s) changé(s) hors bruit")
    for offset in offsets[:args.limit]:
        print(f"  {where(int(offset))}  0x{a[offset]:02X} -> 0x{b[offset]:02X}")


def cmd_value(args: argparse.Namespace) -> None:
    offset = int(args.offset, 0)
    for path in args.dumps:
        raw = load(path)[offset:offset + args.size]
        print(f"{Path(path).name:35s} {raw.hex(' ')}  = {int.from_bytes(raw, 'little')}")


def cmd_track(args: argparse.Namespace) -> None:
    kind = {1: "<u1", 2: "<u2", 4: "<u4"}[args.size]
    values = [int(v, 0) for v in args.values]
    if len(values) != len(args.dumps):
        raise SystemExit("autant de valeurs que de photos")
    match = None
    for value, path in zip(values, args.dumps):
        data = array(path)
        count = len(data) // args.size * args.size
        view = data[:count].view(kind)
        hits = view == value
        match = hits if match is None else match[:len(hits)] & hits[:len(match)]
    offsets = np.flatnonzero(match) * args.size
    print(f"{len(offsets)} offset(s) (alignés sur {args.size} octets)")
    for offset in offsets[:args.limit]:
        print(f"  {where(int(offset))}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    p = sub.add_parser("list", help="lister les photos d'un dossier")
    p.add_argument("folder")
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("find", help="chercher un texte ou des octets")
    p.add_argument("dump")
    p.add_argument("pattern")
    p.add_argument("--hex", action="store_true", help="motif en hexadécimal")
    p.set_defaults(func=cmd_find)
    p = sub.add_parser("flags", help="bits 0 -> 1 stables, entre photos successives")
    p.add_argument("dumps", nargs="+")
    p.add_argument("--limit", type=int, default=40)
    p.set_defaults(func=cmd_flags)
    p = sub.add_parser("diff", help="octets changés entre deux photos, hors bruit")
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--noise", nargs="*", default=[], help="paires de photos où rien n'a été fait")
    p.add_argument("--limit", type=int, default=60)
    p.set_defaults(func=cmd_diff)
    p = sub.add_parser("value", help="valeur d'une adresse sur plusieurs photos")
    p.add_argument("offset")
    p.add_argument("size", type=int)
    p.add_argument("dumps", nargs="+")
    p.set_defaults(func=cmd_value)
    p = sub.add_parser("track", help="offsets où une valeur suit une suite donnée, photo après photo")
    p.add_argument("size", type=int, choices=(1, 2, 4))
    p.add_argument("values", nargs="+", help="une valeur par photo, dans l'ordre de --dumps")
    p.add_argument("--dumps", nargs="+", required=True)
    p.add_argument("--limit", type=int, default=40)
    p.set_defaults(func=cmd_track)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
