"""Option progressive_chapters: a new chapter waits for one more Progressive Chapter item (research/decisions.md, C58).

Each chapter starts with a scene or two, then hands control back until the player goes somewhere. At that moment the
client writes story step - 1, a value no script reads: the next scene does not start until the client writes the step
back. The player can still walk and travel, and go and look for the item.

Every chapter from 2 to 10 is held; each waiting point was seen in the game. Held at the start of chapter 5, on
Liocott Island, the player can still go back to Japan and return (C63).
"""
from __future__ import annotations

from typing import NamedTuple


class NextScene(NamedTuple):
    """Where the story of a chapter goes on once it is open."""
    map: str
    place: str
    """Short: BizHawk cuts what is wider than its window."""
    action: str
    """What to do there, for the log of the client."""
    on_arrival: bool = True
    """The game sets up the scene when the map loads: a player already there has to leave it and come back."""


QUIET_STEPS = {2: 20150, 3: 30200, 4: 40200, 5: 50200, 6: 60200, 7: 70200, 8: 80200, 9: 90200,
               10: 100200}
"""Chapter -> story step at which it waits."""

NEXT_SCENES = {
    2: NextScene("mr19i03", "Raimon dormitory", "walk through the ground floor of the Raimon dormitory, "
                 "whatever the task on the screen says", on_arrival=False),
    3: NextScene("mr20b06", "Hobbes's Hut, Tokyo", "go near Hobbes's Hut, in Tokyo"),
    4: NextScene("mr07b03", "Silvia, Raimon Gate", "talk to Silvia at Raimon Gate", on_arrival=False),
    5: NextScene("mr21b04", "Silvia, Central Park", "talk to Silvia in Central Park, on Liocott Island"),
    6: NextScene("mr22b02", "Travis, Japanese camp", "talk to Travis on the pitch of the Japanese camp, on Liocott "
                 "Island"),
    7: NextScene("mr22b02", "Travis, Japanese camp", "talk to Travis on the pitch of the Japanese camp, on Liocott "
                 "Island"),
    8: NextScene("mr29b04", "Hydra Stadium", "talk to the man at the entrance of Hydra Stadium"),
    9: NextScene("mr22i03", "Japanese camp dorm", "go to the ground floor of the dormitory of the Japanese camp, on "
                 "Liocott Island, and talk to the visitor", on_arrival=False),
    10: NextScene("mr28b01", "Victoirean camp", "go to the Victoirean camp, on Liocott Island"),
}
"""Chapter -> where its next scene is, each seen in the game (research/decisions.md, C59 to C76)."""


def open_messages(chapter: int, room: str) -> tuple[str, str]:
    """What to say when `chapter` opens while the player is on map `room`: (on the screen, in the client)."""
    scene = NEXT_SCENES[chapter]
    if scene.on_arrival and room == scene.map:
        return (f"Chapter {chapter} open: leave this map, come back",
                f"Chapter {chapter} is open. To go on: leave this map and come back, then {scene.action}.")
    return f"Chapter {chapter} open: {scene.place}", f"Chapter {chapter} is open. To go on: {scene.action}."


def items_needed(chapter: int) -> int:
    """Progressive Chapter items needed to play chapter `chapter`: one for each chapter held up to it."""
    return sum(held <= chapter for held in QUIET_STEPS)


def held_step(chapter: int) -> int:
    """Story step of a story held at the start of `chapter`."""
    return QUIET_STEPS[chapter] - 1


def step_to_write(story_step: int, received: int, goal_chapter: int) -> tuple[int, int, bool] | None:
    """(new story step, chapter, now locked) when a story with `received` items has to be held or released, else None.
    Nothing after the goal chapter is locked."""
    for chapter, quiet in QUIET_STEPS.items():
        if story_step == quiet and chapter <= goal_chapter and received < items_needed(chapter):
            return held_step(chapter), chapter, True
        if story_step == held_step(chapter) and received >= items_needed(chapter):
            return quiet, chapter, False
    return None


def reachable_chapter(chapter: int, received: int) -> int:
    """The chapter of the story as the logic sees it: not beyond what the items received open."""
    for held in QUIET_STEPS:
        if received < items_needed(held):
            return min(chapter, held - 1)
    return chapter
