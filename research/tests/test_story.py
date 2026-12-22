"""Tests de story_steps.py sur des instructions fabriquées (pas de ROM)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from ssd import Instruction
from story_steps import Scene, flag_label, local_roles, read_opponents, read_scene, step_after


def test_local_functions_carry_the_step_and_the_match() -> None:
    # 0x3001 (n, 0x2005, paramètre 7) : fonction locale qui règle l'étape avec son paramètre, puis lance un match
    code = [Instruction(1, 0x3001, (1, 1, 5), (1, 0x2005, 7)), Instruction(2, 0x7001, (6, 5), (65541, 7)),
            Instruction(3, 0x3001, (1, 1, 5), (2, 0x2006, 9)), Instruction(4, 0x4046, (5,), (9,)),
            Instruction(5, 0x3001, (1, 1), (3, 0x1000)), Instruction(6, 0x2005, (1,), (30000,)),
            Instruction(7, 0x2006, (1,), (6,)), Instruction(8, 0x404B, (1, 1), (61, 1)),
            Instruction(9, 0x4054, (1, 1, 1), (1, 211, 211)), Instruction(10, 0x4047, (1, 1), (2, 32022100))]
    assert local_roles(code) == {0x2005: {("step", 0)}, 0x2006: {("match", 0)}}
    scene = read_scene(32022000, 2, code, {})
    assert (scene.steps, scene.matches, scene.gifts, scene.flags, scene.scenes) == ([30000], [6], [61], [211], [32022100])


def test_opponents_and_flags() -> None:
    data = bytes(48) + struct.pack("<H", 16).ljust(48, b"\0") + bytes(48) + struct.pack("<H", 29).ljust(48, b"\0")
    assert read_opponents(data) == {1: 16, 3: 29}
    assert flag_label(2) == "région 2" and flag_label(211) == "région 11" and flag_label(40) == "drapeau 40"


def test_step_after_follows_the_scenes_a_match_calls() -> None:
    def scene(number: int, steps: list[int], scenes: list[int]) -> Scene:
        return Scene(number, 10, steps, [], [], [], scenes)

    # le match 15 : sa scène en appelle une autre, qui appelle celle qui règle l'étape ; une boucle ne bloque pas
    known = {s.number: s for s in (scene(800, [], [850]), scene(850, [], [800, 870]), scene(870, [100900], []),
                                   scene(900, [], [999]), scene(950, [101000], [870]))}
    assert step_after(known[800], known) == 100900
    assert step_after(known[950], known) == 101000
    assert step_after(known[900], known) is None
