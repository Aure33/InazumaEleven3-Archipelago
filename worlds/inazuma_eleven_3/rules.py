from __future__ import annotations

from functools import reduce
from operator import and_
from typing import TYPE_CHECKING

from rule_builder.rules import Has, HasAll, HasAny

from .chapters import QUIET_STEPS, items_needed
from .items import PROGRESSIVE_CHAPTER
from .locations import (RECRUITS, RECRUITS_FOR_SURE, VICTORY, friendly_holds_nothing_needed, included_chests, included_friendlies, included_recruits,
                        included_shop_goods)
from .regions import chapter_region

if TYPE_CHECKING:
    from . import InazumaEleven3World


def set_all_rules(world: InazumaEleven3World) -> None:
    for data in included_chests(world.last_chapter, bool(world.options.captain_chests)):
        rules = []
        if data.keys:
            # A chest behind a locked door: the game checks the key in the bag (research/decisions.md, C21).
            rules.append(HasAll(*data.keys))
        if data.region_maps:
            # A chest in a region that only a region map opens on the Japan map (C20, C22, D24).
            rules.append(HasAny(*data.region_maps))
        if data.captain_maps is not None:
            # Behind a captain, a side match of any strength: nobody should wait for it (D51).
            world.get_location(data.name).item_rule = lambda item: not item.advancement
            if data.captain_maps:
                rules.append(HasAll(*data.captain_maps))
        if rules:
            world.set_rule(world.get_location(data.name), reduce(and_, rules))
    for name, good in included_shop_goods(world.last_chapter, world.options.shop_checks.value).items():
        location = world.get_location(name)
        # Nothing needed to go on is placed in a shop: when each good goes on sale is not verified.
        location.item_rule = lambda item: not item.advancement
        if good.region_maps:
            world.set_rule(location, HasAny(*good.region_maps))
    for name, check in included_friendlies(world.last_chapter, bool(world.options.friendly_matches),
                                           world.options.friendly_match_grades.value,
                                           bool(world.options.friendly_match_extra_teams)).items():
        if friendly_holds_nothing_needed(check):
            world.get_location(name).item_rule = lambda item: not item.advancement
        if check.team.region_map:
            world.set_rule(world.get_location(name), Has(check.team.region_map))
    for name in included_recruits(world.last_chapter, world.options.recruits.value):
        if RECRUITS[name] > RECRUITS_FOR_SURE:
            world.get_location(name).item_rule = lambda item: not item.advancement
    if world.options.progressive_chapters:
        for chapter in QUIET_STEPS:
            if chapter <= world.last_chapter:
                entrance = f"{chapter_region(chapter - 1)} -> {chapter_region(chapter)}"
                world.set_rule(world.get_entrance(entrance), Has(PROGRESSIVE_CHAPTER, items_needed(chapter)))
    world.set_completion_rule(Has(VICTORY))
