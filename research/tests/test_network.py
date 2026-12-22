"""Tests de la carte des connexions (network.py), sur des octets fabriqués (pas de ROM)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from network import MILESTONE, TREASURE, open_players, read_network


def node(player: int, kind: int = 1, objective: int = 8, cost: int = 65, extra: bytes = b"") -> bytes:
    return struct.pack("<BBHHHHHHHH", 0, objective, 8, cost, 0, 0, player, kind, 0, 1) + extra


def network() -> bytes:
    title = b"You completed chapter 3!"
    nodes = [node(1), node(20), node(0, MILESTONE, 130, extra=struct.pack("<HHH", 2, 130, len(title)) + title),
             node(30, cost=110), node(0, TREASURE, extra=bytes(4)), node(40, objective=2)]
    links = [(0, 1), (1, 2), (2, 3), (1, 4), (4, 5)]
    return (struct.pack("<H", len(nodes)) + b"".join(nodes) + struct.pack("<H", len(links))
            + bytes(value for pair in links for value in pair))


def test_read_network() -> None:
    nodes, links = read_network(network())
    assert [n.player for n in nodes] == [1, 20, 0, 30, 0, 40]
    assert nodes[2].title == "You completed chapter 3!"
    assert links[-1] == (4, 5)


def test_open_players() -> None:
    nodes, links = read_network(network())
    assert open_players(nodes, links, 3, (0,)) == [65]
    assert open_players(nodes, links, 4, (0,)) == [65, 110]
    assert open_players(nodes, links, 4, (0,), frozenset({20})) == []
