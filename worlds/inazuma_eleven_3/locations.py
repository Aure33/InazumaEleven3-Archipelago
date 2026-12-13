from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import ItemClassification, Location

from .items import GAME_NAME, InazumaEleven3Item
from .location_data import CHESTS, ITEMS, SHOPS, STORY_GIFTS, STORY_MATCHES, ChestData, GiftData, MatchData
from .regions import chapter_region

if TYPE_CHECKING:
    from . import InazumaEleven3World

CHEST_ID_BASE = 1_000
"""A chest's location ID is CHEST_ID_BASE + its chest number (its bit in the opened-chest table)."""
CHAPTER_ID_BASE = 3_000
"""A chapter completion's location ID is CHAPTER_ID_BASE + the chapter."""
MATCH_ID_BASE = 5_000
"""A story match's location ID is MATCH_ID_BASE + its number in the game's match table."""
GIFT_ID_BASE = 6_000
"""A story gift's location ID is GIFT_ID_BASE + its number (location_data.GiftData)."""
SHOP_ID_BASE = 12_000
"""A shop good's location ID is SHOP_ID_BASE + 10 x its shop number + its rank, cheapest first."""
LAST_CHAPTER = 10
"""Beating Little Gigantes ends chapter 10 and the story (research/decisions.md, C24, D25)."""
VICTORY = "Victory"


def chapter_name(chapter: int) -> str:
    return f"Chapter {chapter} Complete"


def chapter_end_step(chapter: int) -> int:
    """Story step set when the chapter ends: the next chapter's first step (chapter x 10 000)."""
    return (chapter + 1) * 10_000


GOAL_EVENT = "Goal"

class ShopGood(NamedTuple):
    shop: int
    map: str
    chapter: int
    region_maps: tuple[str, ...]
    rank: int
    """0 for the cheapest good of its shop: the option shop_checks keeps the ranks below its value."""
    item: int
    price: int


SHOP_GOODS: dict[str, ShopGood] = {
    f"{shop.name} - Buy {name}": ShopGood(shop.number, shop.map, shop.chapter, shop.region_maps, rank, item, price)
    for shop in SHOPS for rank, (item, price, name) in enumerate(shop.goods)
}
"""Option shop_checks: buying a good the first time sends a check (research/decisions.md, C44)."""


def shop_location_id(good: ShopGood) -> int:
    return SHOP_ID_BASE + 10 * good.shop + good.rank


def included_shop_goods(goal: int, checks: int) -> dict[str, ShopGood]:
    """That many goods of each shop that opens before the goal."""
    return {name: good for name, good in SHOP_GOODS.items() if good.rank < checks and good.chapter <= goal}


LOCATION_NAME_TO_ID: dict[str, int] = {
    **{data.name: CHEST_ID_BASE + data.number for data in CHESTS},
    **{chapter_name(chapter): CHAPTER_ID_BASE + chapter for chapter in range(1, LAST_CHAPTER)},
    **{data.name: MATCH_ID_BASE + data.number for data in STORY_MATCHES},
    **{data.name: GIFT_ID_BASE + data.number for data in STORY_GIFTS},
    **{name: shop_location_id(good) for name, good in SHOP_GOODS.items()},
}

LOCATION_NAME_GROUPS: dict[str, set[str]] = {
    "Chests": {data.name for data in CHESTS},
    "Story Matches": {data.name for data in STORY_MATCHES},
    "Chapter Completions": {chapter_name(chapter) for chapter in range(1, LAST_CHAPTER)},
    "Story Gifts": {data.name for data in STORY_GIFTS},
    "Shops": set(SHOP_GOODS),
}


class InazumaEleven3Location(Location):
    game = GAME_NAME


def included_chests(goal: int) -> list[ChestData]:
    return [data for data in CHESTS if data.chapter <= goal]


def included_matches(goal: int) -> list[MatchData]:
    return [data for data in STORY_MATCHES if data.chapter <= goal]


def included_gifts(goal: int) -> list[GiftData]:
    return [data for data in STORY_GIFTS if data.chapter <= goal]


def included_chapter_ends(goal: int) -> list[int]:
    """The chapters whose completion is a location; the goal chapter's completion is the goal itself."""
    return list(range(1, goal))


ITEM_NAMES_BY_NUMBER = {number: name for name, (number, _) in ITEMS.items()}


def original_contents(goal: int) -> list[str]:
    """What the original game gives at the included chests and shuffled story gifts."""
    return ([data.contents[0] for data in included_chests(goal)]
            + [ITEM_NAMES_BY_NUMBER[number] for gift in included_gifts(goal) if gift.shuffled for number in gift.items])


def create_all_locations(world: InazumaEleven3World) -> None:
    goal = world.options.goal_chapter.value

    def add(name: str, chapter: int, address: int | None) -> InazumaEleven3Location:
        region = world.get_region(chapter_region(chapter))
        location = InazumaEleven3Location(world.player, name, address, region)
        region.locations.append(location)
        return location

    for data in included_chests(goal):
        add(data.name, data.chapter, LOCATION_NAME_TO_ID[data.name])
    for data in included_matches(goal):
        add(data.name, data.chapter, LOCATION_NAME_TO_ID[data.name])
    for data in included_gifts(goal):
        add(data.name, data.chapter, LOCATION_NAME_TO_ID[data.name])
    for name, good in included_shop_goods(goal, world.options.shop_checks.value).items():
        add(name, good.chapter, LOCATION_NAME_TO_ID[name])
    for chapter in included_chapter_ends(goal):
        add(chapter_name(chapter), chapter, LOCATION_NAME_TO_ID[chapter_name(chapter)])
    goal_location = add(GOAL_EVENT, goal, None)
    goal_location.place_locked_item(InazumaEleven3Item(VICTORY, ItemClassification.progression, None, world.player))
