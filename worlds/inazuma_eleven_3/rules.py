from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has, HasAll, HasAny

from .locations import VICTORY, included_chests

if TYPE_CHECKING:
    from . import InazumaEleven3World


def set_all_rules(world: InazumaEleven3World) -> None:
    for data in included_chests(world.options.goal_chapter.value):
        rules = []
        if data.keys:
            # A chest behind a locked door: the game checks the key in the bag (research/decisions.md, C21).
            rules.append(HasAll(*data.keys))
        if data.region_maps:
            # A chest in a region that only a region map opens on the Japan map (C20, C22, D24).
            rules.append(HasAny(*data.region_maps))
        if rules:
            rule = rules[0] if len(rules) == 1 else rules[0] & rules[1]
            world.set_rule(world.get_location(data.name), rule)
    world.set_completion_rule(Has(VICTORY))
