"""What changes between the three releases of the game (research/decisions.md, C91, D44).

The world is the same for all of them, made from Team Ogre Attacks!. Bomb Blast and Lightning Bolt put other things in
some chests and shops, leave a few chests out and give the captains of the Exhibition Route other places: the client picks
the data of the release it finds in the game's memory.
"""
from __future__ import annotations

from typing import NamedTuple

from . import other_releases, ram
from .chapters import QUIET_STEPS
from .location_data import CHEST_POSITIONS, CHESTS, ITEMS, POINTS, SHOPS
from .locations import LOCATION_NAME_TO_ID, SHOP_GOODS, FriendlyCheck

POINT_ITEMS = {512: "Friendship Points", 513: "Prestige Points"}
"""Item numbers that stand for points in a chest."""
FIRST_STEP = 10_000


class Contents(NamedTuple):
    """What a chest gives: `quantity` of inventory slot `item`, or `quantity` points of kind `points`."""
    item: int
    points: str
    quantity: int


class Good(NamedTuple):
    """A good of a shop, whose first purchase is a check (option shop_checks)."""
    map: str
    item: int
    price: int
    name: str


class Release(NamedTuple):
    contents: dict[int, tuple[Contents, ...]]
    """Chest number -> what it gives in the original game, which the client takes back: one of these."""
    missing: dict[int, int]
    """Chest this release does not have -> its chapter: the client sends its check during that chapter."""
    places: dict[int, tuple[str, float, float]]
    """Chest number -> its map and its position there."""
    goods: dict[int, Good]
    """Shop location -> the good to buy."""
    captains: dict[int, int]
    """Place of a captain's team in the world -> its place on the route in this release, when it is another one."""

    def friendly_place(self, check: FriendlyCheck) -> int:
        place = check.team.place
        return self.captains.get(place, place) if check.team.route == 1 else place


def named_contents(item_name: str, quantity: int) -> Contents:
    if item_name in POINTS:
        kind, amount = POINTS[item_name]
        return Contents(0, kind, amount)
    return Contents(ITEMS[item_name][0], "", quantity)


def numbered_contents(item: int, quantity: int) -> Contents:
    return Contents(0, POINT_ITEMS[item], quantity) if item in POINT_ITEMS else Contents(item, "", quantity)


def shop_goods(changed: dict[int, tuple[tuple[int, int, str], ...]]) -> dict[int, Good]:
    lists = {shop.number: changed.get(shop.number, shop.goods) for shop in SHOPS}
    return {LOCATION_NAME_TO_ID[name]: Good(good.map, *lists[good.shop][good.rank]) for name, good in SHOP_GOODS.items()}


TEAM_OGRE_ATTACKS = Release(
    {chest.number: (named_contents(*chest.contents),) for chest in CHESTS}, {},
    {chest.number: (chest.map, *CHEST_POSITIONS[chest.number]) for chest in CHESTS if chest.number in CHEST_POSITIONS},
    shop_goods({}), {})
OTHERS = Release(
    {number: tuple(numbered_contents(*given) for given in other_releases.CHEST_CONTENTS[number])
     if number in other_releases.CHEST_CONTENTS else contents
     for number, contents in TEAM_OGRE_ATTACKS.contents.items() if number not in other_releases.MISSING_CHESTS},
    {chest.number: chest.chapter for chest in CHESTS if chest.number in other_releases.MISSING_CHESTS},
    {number: (place[0], *other_releases.CHEST_POSITIONS.get(number, place[1:]))
     for number, place in TEAM_OGRE_ATTACKS.places.items() if number not in other_releases.MISSING_CHESTS},
    shop_goods(other_releases.SHOP_GOODS), other_releases.CAPTAIN_PLACES)
"""Bomb Blast and Lightning Bolt."""


def data_of(release: str | None) -> Release:
    """The data of a release named in ram.RELEASES."""
    return TEAM_OGRE_ATTACKS if release in (None, ram.RELEASES[5]) else OTHERS


def chapter_under_way(chapter: int, story_step: int) -> bool:
    """The story has gone on past the point where the chapter may wait for its item (chapters.py)."""
    return story_step > QUIET_STEPS.get(chapter, FIRST_STEP)
