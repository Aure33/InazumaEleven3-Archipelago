"""Option progressive_chapters: a new chapter waits for one more Progressive Chapter item (research/decisions.md, C58).

Each chapter starts with a scene or two, then hands control back until the player goes somewhere. At that moment the
client writes story step - 1, a value no script reads: the next scene does not start until the client writes the step
back. The player can still walk and travel, and go and look for the item.

Every chapter from 2 to 10 is held; each waiting point was seen in the game. Held at the start of chapter 5, on
Liocott Island, the player can still go back to Japan and return (C63).
"""
from __future__ import annotations

QUIET_STEPS = {2: 20150, 3: 30200, 4: 40200, 5: 50200, 6: 60200, 7: 70200, 8: 80200, 9: 90200,
               10: 100200}
"""Chapter -> story step at which it waits."""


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
