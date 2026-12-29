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
FRIENDLY_ID_BASE = 8_000
"""A friendly match win's location ID is FRIENDLY_ID_BASE + 30 x route + the team's place on it; its grade
locations are 100 (grade A) and 200 (grade S) further."""
CHALLENGE_ID_BASE = 7_000
"""A challenge wins tier's location ID is CHALLENGE_ID_BASE + the number of wins."""
RECRUIT_ID_BASE = 7_300
"""A recruit tier's location ID is RECRUIT_ID_BASE + its number of players, as in the first two games."""
SPECIAL_RECRUIT_ID_BASE = 30_000
"""A special recruit's location ID is SPECIAL_RECRUIT_ID_BASE + the player's number."""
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


class FriendlyTeam(NamedTuple):
    place: int
    """Place of the team on its route, whose record is at ram.COMPETITION_ROUTE + 0x58 x route + 2 x place."""
    chapter: int
    """The chapter after the one where the team can first be met."""
    route: int = 0
    """0 the Extra Competition Route, 1 the Exhibition Route (captains), 2 the Mystery Competition Route."""
    region_map: str = ""
    """Region map needed to reach the captain, or an earlier captain who opens the way."""


class FriendlyCheck(NamedTuple):
    team: FriendlyTeam
    grade: int
    """Least grade value the game must keep for this team: 0 for a plain win."""


FRIENDLY_TEAMS: dict[str, FriendlyTeam] = {
    "All-Girls": FriendlyTeam(1, 3),
    "Neo National": FriendlyTeam(2, 5),
    "Big Waves": FriendlyTeam(6, 6),
    # These two open by beating the one before (research/matchs_amicaux.md, C82).
    "Desert Lions": FriendlyTeam(7, 6),
    "Fire Dragon": FriendlyTeam(8, 6),
    # Option friendly_match_extra_teams: the captains wait on the map from story step 21100 on (C88). Shuriken (Inazuma
    # Station is not reached on foot, C96), Wild, Alpine, Cloister, Royal Academy and Kirkwood are behind another captain,
    # hence one chapter more, and Umbrella behind two.
    "Farm": FriendlyTeam(1, 3, 1),
    "Otaku": FriendlyTeam(2, 3, 1, "Map of Naniwa Land"),
    "Shuriken": FriendlyTeam(3, 4, 1, "Map of Naniwa Land"),
    "Umbrella": FriendlyTeam(4, 5, 1, "Map of Naniwa Land"),
    "Mary Times": FriendlyTeam(5, 3, 1, "Map of Okinawa"),
    "Wild": FriendlyTeam(6, 4, 1, "Map of Okinawa"),
    "Brainwashing": FriendlyTeam(9, 3, 1),
    "Alpine": FriendlyTeam(10, 4, 1),
    "Occult": FriendlyTeam(11, 3, 1, "Map of Nara"),
    "Cloister Divinity": FriendlyTeam(12, 4, 1, "Map of Nara"),
    "Royal Academy": FriendlyTeam(13, 4, 1, "Map of Nara"),
    "Fauxshore": FriendlyTeam(14, 3, 1, "Map of Fukuoka"),
    "Kirkwood": FriendlyTeam(15, 4, 1, "Map of Fukuoka"),
    "Team D": FriendlyTeam(1, 7, 2),
}
FRIENDLY_GRADES = (("", 0, 0), (" (Grade A)", 8, 100), (" (Grade S)", 12, 200))
"""(end of the location name, least grade value, ID offset), in the order of the option's choices."""
FRIENDLY_CHECKS: dict[str, FriendlyCheck] = {
    f"Friendly Match - {name}{suffix}": FriendlyCheck(team, grade)
    for name, team in FRIENDLY_TEAMS.items() for suffix, grade, _ in FRIENDLY_GRADES
}
FRIENDLY_IDS: dict[str, int] = {
    f"Friendly Match - {name}{suffix}": FRIENDLY_ID_BASE + offset + 30 * team.route + team.place
    for name, team in FRIENDLY_TEAMS.items() for suffix, _, offset in FRIENDLY_GRADES
}


def included_friendlies(goal: int, matches: bool, grades: int, extra_teams: bool = False) -> dict[str, FriendlyCheck]:
    """The friendly match locations; `grades` is the value of the option (0 to 2)."""
    allowed = {grade for _, grade, _ in FRIENDLY_GRADES[:grades + 1]} if matches else set()
    return {name: check for name, check in FRIENDLY_CHECKS.items()
            if check.team.chapter <= goal and check.grade in allowed and (extra_teams or not check.team.route)}


def friendly_holds_nothing_needed(check: FriendlyCheck) -> bool:
    """Grade S takes a 5-0, and the extra teams are side matches of any strength: nobody should wait for them."""
    return check.team.route > 0 or check.grade == FRIENDLY_GRADES[-1][1]


CHALLENGE_WIN_TIERS = (1, 3, 5, 10, 15, 20, 25, 30, 40, 50)
"""Same tiers as in the worlds of the first two games."""
CHALLENGE_CHAPTER = 2
"""Random challenges start in chapter 1, after the first story matches; the locations wait for chapter 2 (D36)."""
CHALLENGES: dict[str, int] = {f"Win {wins} Challenge{'s' if wins > 1 else ''}": wins for wins in CHALLENGE_WIN_TIERS}
STORY_CHALLENGE_STEPS = (10300, 11100, 11200, 30200, 71400, 90600, 100400, 100500, 100600)
"""Story step at which each challenge of the story starts: matches 36, 35, 1 or 2, 37, 38, 39, 40, 41 and 42 of the
match table. The game counts them with the random ones (C84)."""


def random_challenges_won(wins: int, story_step: int) -> int:
    """The game's counter less the story's challenges. They are taken off as soon as they can start, so that no tier is
    ever sent early; a story challenge lost that the story lets pass costs one challenge more (D36)."""
    return max(0, wins - sum(story_step >= step for step in STORY_CHALLENGE_STEPS))


def included_challenges(goal: int, tiers: int) -> dict[str, int]:
    """The first `tiers` tiers, when the goal comes after chapter 1."""
    return dict(list(CHALLENGES.items())[:tiers]) if goal >= CHALLENGE_CHAPTER else {}


STORY_ROSTER = frozenset({1, 2, 3, 5, 9, 10, 11, 22, 23, 133, 1017, 1170, 1182, 1204, 1223, 1272, 1274, 1719, 1720,
                          1721, 1722, 1723, 1724, 2129})
"""Player records the story itself brings to the team: the 22 of chapter 1, Direm Ederi (chapter 3) (C85) and Canon
Evans, 1272, who joins just before the match against Team Ogre after the story (C94)."""
RECRUIT_TIERS = {1: 4, 2: 4, 3: 4, 5: 4, 8: 4, 10: 4, 15: 7, 20: 8, 25: 10, 30: 10}
"""Players recruited -> chapter. The Connection System opens in chapter 3 with Direm; the chapters come from the players
its map holds by then without any team level, and whose meeting place is open (D37, D40)."""
RECRUITS_FOR_SURE = 20
"""More players than this take capsules or beaten teams, not read as exactly: nothing needed is placed there."""
RECRUITS: dict[str, int] = {f"Recruit {players} Player{'s' if players > 1 else ''}": players for players in RECRUIT_TIERS}


def players_recruited(roster: bytes) -> int:
    """Players who joined the team, the story's own left out."""
    story = sum(1 << record for record in STORY_ROSTER)
    return (int.from_bytes(roster, "little") & ~story).bit_count()


def included_recruits(goal: int, tiers: int) -> dict[str, int]:
    """Name -> chapter of the first `tiers` tiers, those reachable before the goal."""
    return {name: RECRUIT_TIERS[players] for name, players in list(RECRUITS.items())[:tiers]
            if RECRUIT_TIERS[players] <= goal}


class SpecialRecruit(NamedTuple):
    player: int
    record: int
    """The player's record, his bit in the roster table."""
    chapter: int


SPECIAL_RECRUITS: dict[str, SpecialRecruit] = {
    "Recruit Dolph Hensen": SpecialRecruit(3029, 1742, 6),
    "Recruit Bilal Kalil": SpecialRecruit(3043, 1752, 6),
    "Recruit Changsu Choi": SpecialRecruit(3070, 1775, 6),
}
"""The captains of Big Waves, Desert Lions and Fire Dragon, objectives of the Connection Map. Their teams can be recruited
from chapter 5 on; same chapter as their friendly matches (D37)."""


def in_roster(roster: bytes, record: int) -> bool:
    return record // 8 < len(roster) and roster[record // 8] >> (record % 8) & 1 == 1


def included_special_recruits(goal: int, wanted: bool) -> dict[str, SpecialRecruit]:
    return {name: data for name, data in SPECIAL_RECRUITS.items() if wanted and data.chapter <= goal}


LOCATION_NAME_TO_ID: dict[str, int] = {
    **{data.name: CHEST_ID_BASE + data.number for data in CHESTS},
    **{chapter_name(chapter): CHAPTER_ID_BASE + chapter for chapter in range(1, LAST_CHAPTER + 1)},
    **{data.name: MATCH_ID_BASE + data.number for data in STORY_MATCHES},
    **{data.name: GIFT_ID_BASE + data.number for data in STORY_GIFTS},
    **FRIENDLY_IDS,
    **{name: CHALLENGE_ID_BASE + wins for name, wins in CHALLENGES.items()},
    **{name: RECRUIT_ID_BASE + players for name, players in RECRUITS.items()},
    **{name: SPECIAL_RECRUIT_ID_BASE + data.player for name, data in SPECIAL_RECRUITS.items()},
    **{name: shop_location_id(good) for name, good in SHOP_GOODS.items()},
}

LOCATION_NAME_GROUPS: dict[str, set[str]] = {
    "Chests": {data.name for data in CHESTS},
    "Captain Chests": {data.name for data in CHESTS if data.captain_maps is not None},
    "Story Matches": {data.name for data in STORY_MATCHES},
    "Chapter Completions": {chapter_name(chapter) for chapter in range(1, LAST_CHAPTER + 1)},
    "Story Gifts": {data.name for data in STORY_GIFTS},
    "Friendly Matches": {name for name, check in FRIENDLY_CHECKS.items() if not check.grade},
    "Friendly Match Grades": {name for name, check in FRIENDLY_CHECKS.items() if check.grade},
    "Challenges": set(CHALLENGES),
    "Recruits": set(RECRUITS),
    "Special Recruits": set(SPECIAL_RECRUITS),
    "Shops": set(SHOP_GOODS),
}


class InazumaEleven3Location(Location):
    game = GAME_NAME


def included_chests(goal: int, captains: bool = False) -> list[ChestData]:
    """`captains`: the option captain_chests, which adds the chests that only a win against a captain opens."""
    return [data for data in CHESTS if data.chapter <= goal and (captains or data.captain_maps is None)]


def included_matches(goal: int) -> list[MatchData]:
    return [data for data in STORY_MATCHES if data.chapter <= goal]


def included_gifts(goal: int) -> list[GiftData]:
    return [data for data in STORY_GIFTS if data.chapter <= goal]


def included_chapter_ends(goal: int, after_story: bool = False) -> list[int]:
    """The chapters whose completion is a location; the goal chapter's completion is the goal itself, unless the goal
    comes after the story."""
    return list(range(1, goal + 1 if after_story else goal))


ITEM_NAMES_BY_NUMBER = {number: name for name, (number, _) in ITEMS.items()}


def original_contents(goal: int, captains: bool = False) -> list[str]:
    """What the original game gives at the included chests and shuffled story gifts."""
    return ([data.contents[0] for data in included_chests(goal, captains)]
            + [ITEM_NAMES_BY_NUMBER[number] for gift in included_gifts(goal) if gift.shuffled for number in gift.items])


def region_maps_needed(world: InazumaEleven3World) -> list[tuple[str, ...]]:
    """The region maps asked by the included locations: any one of each tuple opens the location (rules.py)."""
    options = world.options
    goal = world.last_chapter
    chests = included_chests(goal, bool(options.captain_chests))
    needed = [data.region_maps for data in chests]
    needed += [(region_map,) for data in chests for region_map in data.captain_maps or ()]
    needed += [good.region_maps for good in included_shop_goods(goal, options.shop_checks.value).values()]
    needed += [(check.team.region_map,) for check in included_friendlies(
        goal, bool(options.friendly_matches), options.friendly_match_grades.value,
        bool(options.friendly_match_extra_teams)).values() if check.team.region_map]
    return [region_maps for region_maps in dict.fromkeys(needed) if region_maps]


def create_all_locations(world: InazumaEleven3World) -> None:
    goal = world.last_chapter

    def add(name: str, chapter: int, address: int | None) -> InazumaEleven3Location:
        region = world.get_region(chapter_region(chapter))
        location = InazumaEleven3Location(world.player, name, address, region)
        region.locations.append(location)
        return location

    for data in included_chests(goal, bool(world.options.captain_chests)):
        add(data.name, data.chapter, LOCATION_NAME_TO_ID[data.name])
    for data in included_matches(goal):
        add(data.name, data.chapter, LOCATION_NAME_TO_ID[data.name])
    for data in included_gifts(goal):
        add(data.name, data.chapter, LOCATION_NAME_TO_ID[data.name])
    for name, check in included_friendlies(goal, bool(world.options.friendly_matches),
                                           world.options.friendly_match_grades.value,
                                           bool(world.options.friendly_match_extra_teams)).items():
        add(name, check.team.chapter, LOCATION_NAME_TO_ID[name])
    for name in included_challenges(goal, world.options.challenge_wins.value):
        add(name, CHALLENGE_CHAPTER, LOCATION_NAME_TO_ID[name])
    for name, chapter in included_recruits(goal, world.options.recruits.value).items():
        add(name, chapter, LOCATION_NAME_TO_ID[name])
    for name, data in included_special_recruits(goal, bool(world.options.special_recruits)).items():
        add(name, data.chapter, LOCATION_NAME_TO_ID[name])
    for name, good in included_shop_goods(goal, world.options.shop_checks.value).items():
        add(name, good.chapter, LOCATION_NAME_TO_ID[name])
    for chapter in included_chapter_ends(goal, bool(world.options.goal)):
        add(chapter_name(chapter), chapter, LOCATION_NAME_TO_ID[chapter_name(chapter)])
    goal_location = add(GOAL_EVENT, goal, None)
    goal_location.place_locked_item(InazumaEleven3Item(VICTORY, ItemClassification.progression, None, world.player))
