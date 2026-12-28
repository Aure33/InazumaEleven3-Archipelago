"""BizHawk client: sends the checks read in the game's memory and gives the received items. The ROM is not modified;
only the option exp_multiplier changes one instruction of the game in memory (experience.py).

A chest still gives its original item and the client takes it back right after; received items are added to the bag (or
to the points), and how many were given is kept in the save, at ram.RECEIVED_ITEMS_COUNTER, so a reload never gives
them twice. Modelled on the Inazuma Eleven 2 client.
"""
from __future__ import annotations

import logging
import re
from collections.abc import Collection, Iterable
from typing import TYPE_CHECKING, NamedTuple

from NetUtils import ClientStatus, NetworkItem
import worlds._bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from . import ram
from .chapters import open_messages, reachable_chapter, step_to_write
from .chest_text import WORDS, chest_in_reach, message, player_position, pointer_bytes
from .death import DeathTracker, lose_writes, match_state, points_left, title_writes
from .experience import exp_word, needs_patch
from .items import GAME_NAME, ITEM_NAME_TO_ID, PROGRESSIVE_CHAPTER
from .location_data import ITEMS, POINTS, STORY_GIFTS, STORY_MATCHES, GiftData
from .locations import (CHALLENGES, CHAPTER_ID_BASE, CHEST_ID_BASE, FRIENDLY_CHECKS, FRIENDLY_IDS, LAST_CHAPTER,
                        LOCATION_NAME_TO_ID, RECRUITS, SPECIAL_RECRUITS, FriendlyCheck,
                        chapter_end_step, in_roster, players_recruited, random_challenges_won)
from .options import DeathLinkPenalty, Goal
from .releases import TEAM_OGRE_ATTACKS, Contents, Good, Release, chapter_under_way, data_of
from .rom import PATCH_FILE_ENDING
from .shop_items import LANGUAGE_ITEM, SHOP_ITEMS
from .shops import (find_table, language_of, offer_name, price_of, record_address, renamed, scramble, unscramble)

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

logger = logging.getLogger("Client")

MAP_CODE = re.compile(rb"mr\d\d[a-z]\d\d\0")
ITEM_NAMES = {ap_id: name for name, ap_id in ITEM_NAME_TO_ID.items()}
POINTS_BY_ID = {ITEM_NAME_TO_ID[name]: (kind, amount) for name, (kind, amount) in POINTS.items()}
STORY_STEPS = {
    **{LOCATION_NAME_TO_ID[data.name]: data.story_step for data in STORY_MATCHES},
    **{CHAPTER_ID_BASE + chapter: chapter_end_step(chapter) for chapter in range(1, LAST_CHAPTER + 1)},
    **{LOCATION_NAME_TO_ID[data.name]: data.story_step for data in STORY_GIFTS},
}
"""Story match, chapter completion or story gift location -> the story step that shows it done."""
SHUFFLED_GIFTS = {LOCATION_NAME_TO_ID[data.name]: data for data in STORY_GIFTS if data.shuffled}
"""Story gift location -> the gift, for the gifts whose item is in the pool: the client takes them back."""
DOOR_KEY_IDS = frozenset(number for name, (number, kind) in ITEMS.items() if kind == "key" and "key" in name.lower())
"""Door keys: the doors check them in the bag, so their quantity is kept equal to the number received (IE2 D16)."""

READ_LIMIT = 0x8000
"""Most bytes read at once: the answer of BizHawk, in base64, has to stay under 64 KiB."""


class Snapshot(NamedTuple):
    map_code: bytes
    story_step: int
    chests: bytes
    inventory: bytes
    points: dict[str, int]
    counter: int
    route: bytes = b""
    """Records of the competition routes (ram.COMPETITION_ROUTE)."""
    challenge_wins: int = 0
    """The game's counter of challenges won, story challenges included (ram.CHALLENGE_WINS)."""
    roster: bytes = b""
    """Players who joined the team (ram.ROSTER)."""
    after_story: int = 0
    """The steps done of the quest after the story (ram.AFTER_STORY_QUEST)."""


def goal_reached(snapshot: Snapshot, slot_data: dict | None) -> bool:
    """The goal of the slot: Team Ogre beaten after the story, or the story step that ends the goal chapter."""
    slot_data = slot_data or {}
    if slot_data.get("goal") == Goal.option_team_ogre:
        return bool(snapshot.after_story & ram.TEAM_OGRE_BEATEN)
    step = slot_data.get("goal_story_step", 0)
    return bool(step) and snapshot.story_step >= step


def release_of(signature: bytes, version: bytes) -> str | None:
    """The release whose code this is (ram.RELEASES), or None for another game."""
    if signature != ram.CODE_SIGNATURE or version[1:] != bytes.fromhex("00a0e3"):
        return None
    return ram.RELEASES.get(version[0])


def tracker_keys(team: int, slot: int) -> dict[str, str]:
    """Data storage keys read by the PopTracker pack: the current map code (to open its tab) and the story chapter
    (what is reachable now)."""
    return {"map": f"inazuma_eleven_3_map_{team}_{slot}", "chapter": f"inazuma_eleven_3_chapter_{team}_{slot}"}


def chapter_of(story_step: int) -> int:
    """The chapter of a story step (chapter x 10000 + step), the after-game counted as the last one."""
    return max(1, min(LAST_CHAPTER, story_step // 10_000))


def in_game(map_code: bytes) -> bool:
    """A save is loaded and the player is on a map: the map code is empty on the title screen."""
    return MAP_CODE.fullmatch(map_code) is not None


def chest_opened(chests: bytes, number: int) -> bool:
    return 0 <= number < len(chests) * 8 and chests[number // 8] >> (number % 8) & 1 == 1


FRIENDLY_BY_ID = {FRIENDLY_IDS[name]: check for name, check in FRIENDLY_CHECKS.items()}


CHALLENGE_WINS_BY_ID = {LOCATION_NAME_TO_ID[name]: wins for name, wins in CHALLENGES.items()}
RECRUITS_BY_ID = {LOCATION_NAME_TO_ID[name]: players for name, players in RECRUITS.items()}
SPECIAL_RECRUIT_RECORDS = {LOCATION_NAME_TO_ID[name]: data.record for name, data in SPECIAL_RECRUITS.items()}


def friendly_done(route: bytes, check: FriendlyCheck, data: Release = TEAM_OGRE_ATTACKS) -> bool:
    """At least one win against the team, with the grade the location asks for."""
    start = ram.COMPETITION_ROUTE_SIZE * check.team.route + 2 * data.friendly_place(check)
    record = int.from_bytes(route[start:start + 2], "little")
    return record >> 5 >= 1 and record & 31 >= check.grade


def done_locations(snapshot: Snapshot, location_ids: Collection[int], data: Release = TEAM_OGRE_ATTACKS) -> set[int]:
    """Locations among `location_ids` that the game shows as done: story step reached, friendly match enough
    challenges won or players recruited, or chest opened. A chest this release does not have is done in its chapter."""
    won = random_challenges_won(snapshot.challenge_wins, snapshot.story_step)
    recruited = players_recruited(snapshot.roster)
    return {location_id for location_id in location_ids
            if (snapshot.story_step >= STORY_STEPS[location_id] if location_id in STORY_STEPS
                else friendly_done(snapshot.route, FRIENDLY_BY_ID[location_id], data) if location_id in FRIENDLY_BY_ID
                else won >= CHALLENGE_WINS_BY_ID[location_id] if location_id in CHALLENGE_WINS_BY_ID
                else recruited >= RECRUITS_BY_ID[location_id] if location_id in RECRUITS_BY_ID
                else in_roster(snapshot.roster, SPECIAL_RECRUIT_RECORDS[location_id])
                if location_id in SPECIAL_RECRUIT_RECORDS
                else chapter_under_way(data.missing[location_id - CHEST_ID_BASE], snapshot.story_step)
                if location_id - CHEST_ID_BASE in data.missing
                else chest_opened(snapshot.chests, location_id - CHEST_ID_BASE))}


def newly_opened(before: bytes, after: bytes, numbers: Iterable[int]) -> list[int]:
    return [number for number in numbers if chest_opened(after, number) and not chest_opened(before, number)]


def given_amount(contents: Contents, before: Snapshot, after: Snapshot) -> int:
    """How much of `contents` the game added between two readings."""
    if contents.points:
        return after.points[contents.points] - before.points[contents.points]
    return after.inventory[contents.item] - before.inventory[contents.item]


def received_writes(snapshot: Snapshot, received_ids: list[int]) -> tuple[dict[int, int], dict[str, int]]:
    """(inventory slot -> new quantity, points kind -> new total) once every item after the first `counter` received is
    added."""
    quantities: dict[int, int] = {}
    points: dict[str, int] = {}
    for ap_id in received_ids[snapshot.counter:]:
        if ap_id == ITEM_NAME_TO_ID[PROGRESSIVE_CHAPTER]:
            continue  # nothing in the game: hold_chapters counts them
        if ap_id in POINTS_BY_ID:
            kind, amount = POINTS_BY_ID[ap_id]
            points[kind] = min(points.get(kind, snapshot.points[kind]) + amount, ram.POINTS_CAP)
        elif 0 < ap_id < len(snapshot.inventory):
            quantities[ap_id] = min(quantities.get(ap_id, snapshot.inventory[ap_id]) + 1, ram.ITEM_CAP)
        else:
            logger.warning(f"Received an unknown item ID {ap_id}, skipped")
    return quantities, points


def key_quantities(inventory: bytes, received_ids: list[int]) -> dict[int, int]:
    """Door keys whose quantity in the bag differs from the number received: slot -> the quantity to write. A key
    bought in a shop is taken back."""
    return {key: received_ids.count(key) for key in sorted(DOOR_KEY_IDS) if inventory[key] != received_ids.count(key)}


def gift_take_backs(floors: dict[int, int], snapshot: Snapshot,
                    gifts: Iterable[GiftData]) -> tuple[dict[int, int], dict[int, int]]:
    """(new floors, inventory slot -> quantity to write) for the story gifts to take back. Before its story step, the
    floor of a gift's item is the least quantity seen in the bag, raised by what the client gives (give_items); the
    scene gives the item just before the step, so once the step is reached one copy is removed if the bag holds more
    than the floor (the item chosen, for a gift with a choice). A gift given while the client was closed is not seen:
    the player keeps it."""
    floors = dict(floors)
    writes: dict[int, int] = {}
    for gift in gifts:
        for item in gift.items:
            quantity = snapshot.inventory[item]
            if snapshot.story_step < gift.story_step:
                floors[item] = min(floors.get(item, quantity), quantity)
            elif item in floors and quantity > floors.pop(item):
                writes[item] = quantity - 1
    return floors, writes


def bought(price: int, spent: int, added: int) -> bool:
    """Whether a good was bought between two readings, from the points spent and the quantity added."""
    return 0 < price <= spent and added > 0


def chapter_items(ctx: BizHawkClientContext) -> int:
    """Progressive Chapter items received (option progressive_chapters)."""
    wanted = ITEM_NAME_TO_ID[PROGRESSIVE_CHAPTER]
    return sum(network_item.item == wanted for network_item in ctx.items_received)


def points_addresses() -> dict[str, int]:
    return {"Prestige Points": ram.PRESTIGE_POINTS, "Friendship Points": ram.FRIENDSHIP_POINTS}


class InazumaEleven3Client(BizHawkClient):
    game = GAME_NAME
    system = "3DS"
    patch_suffix = PATCH_FILE_ENDING  # lets the Launcher open the .apie3 file

    def __init__(self) -> None:
        super().__init__()
        self.previous: Snapshot | None = None
        self.pending: list[int] = []
        """Chests opened on this map whose original item has not been taken back yet."""
        self.gift_floors: dict[int, int] = {}
        """Item of a story gift not given yet -> the quantity the bag would hold without it (gift_take_backs)."""
        self.sent_to_tracker: dict[str, object] = {}
        self.scouted: dict | None = None
        """The context's scouted items when they were asked for: a disconnection replaces that dictionary."""
        self.chest_text_seen: tuple | None = None
        """What the chest message was last chosen from: nothing is changed while the player stands still."""
        self.shop_told: str = ""
        """The shop room whose checks were listed since the player came in."""
        self.item_table: int | None = None
        """Address of the game's table of items (shops.py), once found."""
        self.table_missing_from: str = ""
        """The room where the table was last looked for in vain."""
        self.renamed: set[int] = set()
        """Goods whose name in the table may not be the game's own."""
        self.release: str | None = None
        self.data = TEAM_OGRE_ATTACKS
        self.goal_warned = False
        self.death = DeathTracker()
        self.previous_death_link = 0.0

    async def validate_rom(self, ctx: BizHawkClientContext) -> bool:
        try:
            signature, version = await bizhawk.read(ctx.bizhawk_ctx, [
                (ram.CODE_START, len(ram.CODE_SIGNATURE), ram.FCRAM), (ram.VERSION_INSTRUCTION, 4, ram.FCRAM)])
        except bizhawk.RequestFailedError:
            return False
        release = release_of(signature, version)
        if release is None:
            return False
        logger.info(f"Inazuma Eleven 3: {release}")
        self.previous, self.pending, self.sent_to_tracker, self.gift_floors = None, [], {}, {}
        self.scouted, self.chest_text_seen, self.shop_told = None, None, ""
        self.release, self.data, self.goal_warned = release, data_of(release), False
        self.item_table, self.table_missing_from = None, ""
        self.renamed = {good.item for good in self.data.goods.values()}  # unknown: the first pass looks at all of them
        self.death = DeathTracker()  # a new game: nothing seen yet
        ctx.game = self.game
        ctx.items_handling = 0b111  # every item comes from the server, own world included (chests are taken back)
        ctx.want_slot_data = True
        ctx.watcher_timeout = 0.5
        return True

    async def read_snapshot(self, ctx: BizHawkClientContext) -> Snapshot:
        map_code, step, chests, inventory, points, counter, route, wins, roster, quest = await bizhawk.read(ctx.bizhawk_ctx, [
            (ram.CURRENT_MAP, 8, ram.FCRAM),
            (ram.STORY_STEP, 4, ram.FCRAM),
            (ram.OPENED_CHESTS, ram.OPENED_CHESTS_SIZE, ram.FCRAM),
            (ram.INVENTORY, ram.INVENTORY_SIZE, ram.FCRAM),
            (ram.PRESTIGE_POINTS, 8, ram.FCRAM),
            (ram.RECEIVED_ITEMS_COUNTER, 2, ram.FCRAM),
            (ram.COMPETITION_ROUTE, ram.COMPETITION_ROUTE_SIZE * ram.COMPETITION_ROUTES, ram.FCRAM),
            (ram.CHALLENGE_WINS, 4, ram.FCRAM),
            (ram.ROSTER, ram.ROSTER_SIZE, ram.FCRAM),
            (ram.AFTER_STORY_QUEST, 4, ram.FCRAM),
        ])
        return Snapshot(map_code, int.from_bytes(step, "little"), chests, inventory,
                        {"Prestige Points": int.from_bytes(points[:4], "little"),
                         "Friendship Points": int.from_bytes(points[4:], "little")},
                        int.from_bytes(counter, "little"), route, int.from_bytes(wins, "little"), roster,
                        int.from_bytes(quest, "little"))

    async def game_watcher(self, ctx: BizHawkClientContext) -> None:
        if ctx.server is None or ctx.server.socket.closed or ctx.slot is None:
            return
        self.warn_of_goal(ctx)
        try:
            await self.scout(ctx)
            snapshot = await self.read_snapshot(ctx)
            if not in_game(snapshot.map_code):
                self.previous, self.pending, self.gift_floors = None, [], {}
                if self.death.on_title_screen() and self.death_link_on(ctx):
                    await self.send_death(ctx)
                return
            new_checks = done_locations(snapshot, ctx.server_locations, self.data) - ctx.locations_checked
            if new_checks:
                ctx.locations_checked |= new_checks
                await ctx.check_locations(new_checks)
                await self.tell_found_items(ctx, new_checks)
            await self.set_chest_text(ctx, snapshot)
            self.tell_shop(ctx, snapshot)
            await self.set_exp_multiplier(ctx)
            await self.send_to_tracker(ctx, snapshot)
            snapshot = await self.take_back_original_items(ctx, snapshot)
            snapshot = await self.take_back_gifts(ctx, snapshot)
            snapshot = await self.check_shops(ctx, snapshot)
            if (ctx.slot_data or {}).get("shop_checks", True):
                await self.set_shop_names(ctx, snapshot)
            if not ctx.finished_game and goal_reached(snapshot, ctx.slot_data):
                await ctx.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
                ctx.finished_game = True
            snapshot = await self.handle_death_link(ctx, snapshot)
            snapshot = await self.give_items(ctx, snapshot)
            snapshot = await self.enforce_keys(ctx, snapshot)
            if (ctx.slot_data or {}).get("progressive_chapters"):
                snapshot = await self.hold_chapters(ctx, snapshot)
            self.previous = snapshot
        except bizhawk.RequestFailedError:
            pass

    def warn_of_goal(self, ctx: BizHawkClientContext) -> None:
        """The match of the goal "team_ogre" is only in Team Ogre Attacks! (C90): say it once, before hours of play."""
        if self.goal_warned or (ctx.slot_data or {}).get("goal") != Goal.option_team_ogre:
            return
        self.goal_warned = True
        if self.release != ram.RELEASES[5]:
            logger.warning(f"The goal of this slot, beating Team Ogre after the story, does not exist in {self.release}: "
                           f"play it with {ram.RELEASES[5]}.")

    def death_link_on(self, ctx: BizHawkClientContext) -> bool:
        return bool((ctx.slot_data or {}).get("death_link"))

    async def send_death(self, ctx: BizHawkClientContext) -> None:
        await ctx.send_death(f"{ctx.player_names[ctx.slot]} lost a match.")
        self.previous_death_link = ctx.last_death_link

    async def handle_death_link(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Option death_link (death.py): send a death for a defeat, apply a received one."""
        if not self.death_link_on(ctx):
            return snapshot
        points_penalty = ctx.slot_data.get("death_link_penalty") != DeathLinkPenalty.option_title_screen
        if "DeathLink" not in ctx.tags:
            await ctx.update_death_link(True)
            self.previous_death_link = ctx.last_death_link
        if self.previous_death_link != ctx.last_death_link:
            self.previous_death_link = ctx.last_death_link
            self.death.receive()
            outside = "you lose 20% of your points" if points_penalty else "you go back to your last save"
            logger.info(f"DeathLink: you lose the match being played, or else {outside}.")
        mode, kind, result, phase, goals, clock, losses, busy, step = await bizhawk.read(ctx.bizhawk_ctx, [
            (ram.GAME_MODE, 4, ram.FCRAM), (ram.MATCH_KIND, 4, ram.FCRAM), (ram.MATCH_RESULT, 4, ram.FCRAM),
            (ram.MATCH_PHASE, 1, ram.FCRAM), (ram.MATCH_GOALS, 2, ram.FCRAM), (ram.MATCH_TIME, 4, ram.FCRAM),
            (ram.CHALLENGE_LOSSES, 4, ram.FCRAM), (ram.SCENE_BUSY, 4, ram.FCRAM), (ram.SCENE_STEP, 4, ram.FCRAM)])
        state = match_state(mode, kind, result, phase, goals, clock, snapshot.story_step, losses, busy + step)
        send, action = self.death.in_game(state, points_penalty)
        if send:
            await self.send_death(ctx)
        if action is None:
            return snapshot
        if action == "points":
            return await self.take_points(ctx, snapshot)
        writes = lose_writes(state) if action == "lose" else title_writes()
        guards = [(ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM), (ram.GAME_MODE, mode, ram.FCRAM)]
        if action == "lose":  # the match may have ended since the reading
            guards.append((ram.MATCH_RESULT, result, ram.FCRAM))
        else:  # a scene may have started
            guards += [(ram.SCENE_BUSY, busy, ram.FCRAM), (ram.SCENE_STEP, step, ram.FCRAM)]
        written = await bizhawk.guarded_write(
            ctx.bizhawk_ctx, [(address, data, ram.FCRAM) for address, data in writes], guards)
        if action == "title" and written:
            await bizhawk.display_message(ctx.bizhawk_ctx, "DeathLink: back to your last save")
        elif action == "title":
            self.death.receive()  # the game moved on before the write: try again at the next pass
        return snapshot

    async def take_points(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """The points penalty of a received death: 20% of each kind, said in BizHawk."""
        left = {kind: points_left(total) for kind, total in snapshot.points.items()}
        addresses = points_addresses()
        guards = [(ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM)]
        guards += [(addresses[kind], total.to_bytes(4, "little"), ram.FCRAM) for kind, total in snapshot.points.items()]
        writes = [(addresses[kind], total.to_bytes(4, "little"), ram.FCRAM) for kind, total in left.items()]
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            self.death.receive()  # the points changed before the write: try again at the next pass
            return snapshot
        # Short: BizHawk cuts what is wider than its window.
        message = "DeathLink: " + ", ".join(f"-{snapshot.points[kind] - total} {kind.removesuffix(' Points')}"
                                            for kind, total in left.items())
        logger.info(message)
        await bizhawk.display_message(ctx.bizhawk_ctx, message)
        return snapshot._replace(points=left)

    async def scout(self, ctx: BizHawkClientContext) -> None:
        """Ask once per connection what every location of the slot holds, to say it to the player (no hint is made)."""
        if self.scouted is not ctx.locations_info and ctx.server_locations:
            await ctx.send_msgs([{"cmd": "LocationScouts", "create_as_hint": 0,
                                  "locations": sorted(ctx.server_locations)}])
            self.scouted = ctx.locations_info

    async def tell_found_items(self, ctx: BizHawkClientContext, location_ids: Collection[int]) -> None:
        """Say in BizHawk what each new check held and for whom. Nothing is said of a check made before the answer of
        scout."""
        for location_id in sorted(location_ids):
            found = ctx.locations_info.get(location_id)
            if found is None:
                continue
            name = ctx.item_names.lookup_in_slot(found.item, found.player)
            await bizhawk.display_message(ctx.bizhawk_ctx, f"Found your {name}" if found.player == ctx.slot
                                          else f"Sent {name} to {ctx.player_names[found.player]}")

    def goods_to_check(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> dict[int, tuple[Good, NetworkItem]]:
        """Item number -> the good and what its check holds, for the goods still to buy in this room, cheapest first."""
        room = snapshot.map_code.rstrip(b"\0").decode("ascii", "replace")
        left = ctx.server_locations - ctx.checked_locations - ctx.locations_checked
        goods = [(good, ctx.locations_info[location_id]) for location_id, good in self.data.goods.items()
                 if good.map == room and location_id in left and location_id in ctx.locations_info]
        return {good.item: (good, found) for good, found in sorted(goods, key=lambda pair: (pair[0].price, pair[0].name))}

    def tell_shop(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """List in the client, once per visit, what the goods still to buy in this shop send."""
        room = snapshot.map_code.rstrip(b"\0").decode("ascii", "replace")
        if room == self.shop_told or not ctx.locations_info:  # the answer of scout may be on its way
            return
        self.shop_told = room
        for good, found in self.goods_to_check(ctx, snapshot).values():
            logger.info(f"{good.name}: buy it for {ctx.item_names.lookup_in_slot(found.item, found.player)} "
                        f"({ctx.player_names[found.player]})")

    async def find_item_table(self, ctx: BizHawkClientContext, room: str) -> int | None:
        """The table of the items, looked for once per room while it is missing."""
        if self.item_table is None and self.table_missing_from != room:
            memory = b""
            for start in range(0, ram.ITEM_TABLE_AREA_SIZE, READ_LIMIT):
                memory += (await bizhawk.read(ctx.bizhawk_ctx, [
                    (ram.ITEM_TABLE_AREA + start, READ_LIMIT, ram.FCRAM)]))[0]
            self.item_table = find_table(memory)
            self.table_missing_from = room if self.item_table is None else ""
        return self.item_table

    async def set_shop_names(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """In a shop's room, name each good still to check after what it sends; elsewhere, give back its own name."""
        offers = self.goods_to_check(ctx, snapshot)
        items = sorted(self.renamed | offers.keys())
        if not items:
            return
        room = snapshot.map_code.rstrip(b"\0").decode("ascii", "replace")
        table = await self.find_item_table(ctx, room)
        if table is None:
            return
        ogre = self.data is TEAM_OGRE_ATTACKS
        addresses = [record_address(table, item, ogre) for item in (LANGUAGE_ITEM, *items)]
        records = await bizhawk.read(ctx.bizhawk_ctx, [
            (address, ram.ITEM_RECORD_SIZE, ram.FCRAM) for address in addresses])
        language, *clear = [unscramble(record) for record in records]
        spoken = language_of(language)
        prices = {good.item: good.price for good in self.data.goods.values()}
        if spoken is None or any(price_of(record) != prices[item] for item, record in zip(items, clear, strict=True)):
            self.item_table, self.table_missing_from = None, room  # not the table we know: look again elsewhere
            return
        guards, writes = [(ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM)], []
        for item, address, scrambled, record in zip(items, addresses[1:], records[1:], clear, strict=True):
            if item in offers:
                found = offers[item][1]
                name = offer_name(ctx.item_names.lookup_in_slot(found.item, found.player), ctx.player_names[found.player])
            else:
                name = SHOP_ITEMS[item][1][spoken]
            wanted = scramble(renamed(record, name))
            if wanted != scrambled:
                writes.append((address, wanted, ram.FCRAM))
        if not writes or await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            self.renamed = set(offers)

    async def set_chest_text(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """Near a closed chest, the game's reward messages say what the chest really holds (chest_text.py)."""
        eye, view, busy, *tables = await bizhawk.read(ctx.bizhawk_ctx, [
            (ram.CAMERA_EYE, 12, ram.FCRAM), (ram.CAMERA_VIEW, 48, ram.FCRAM), (ram.SCENE_BUSY, 4, ram.FCRAM),
            *((text.pointers, 4 * len(text.originals), ram.FCRAM) for text in ram.CHEST_TEXTS)])
        position = player_position(eye, view)
        if any(busy) or position is None:  # a message may be on the screen: leave it as it is
            return
        if any(table not in (pointer_bytes(text, True), pointer_bytes(text, False))
               for text, table in zip(ram.CHEST_TEXTS, tables)):  # not the code we know
            return
        # The message is made when the chest opens: while the player stands still, it is left as it is.
        seen = (snapshot.map_code, position, len(ctx.locations_info))
        if seen == self.chest_text_seen:
            return
        chests = {location - CHEST_ID_BASE for location in ctx.server_locations
                  if location - CHEST_ID_BASE in self.data.contents}
        number = chest_in_reach(snapshot.map_code.rstrip(b"\0").decode("ascii", "replace"), position, snapshot.chests,
                                chapter_of(snapshot.story_step), chests, self.data.places)
        found = None if number is None else ctx.locations_info.get(CHEST_ID_BASE + number)
        writes = []
        for words, text, table in zip(WORDS, ram.CHEST_TEXTS, tables):
            wanted = pointer_bytes(text, found is not None)
            if found is not None:
                other = None if ctx.slot_concerns_self(found.player) else ctx.player_names[found.player]
                writes.append((text.buffer, message(words, ctx.item_names.lookup_in_slot(found.item, found.player), other),
                               ram.FCRAM))
            if table != wanted:
                writes.append((text.pointers, wanted, ram.FCRAM))
        if writes and not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes,
                                                      [(ram.SCENE_BUSY, busy, ram.FCRAM)]):
            return
        self.chest_text_seen = seen

    async def set_exp_multiplier(self, ctx: BizHawkClientContext) -> None:
        """Option exp_multiplier (experience.py). Checked at every pass: a reboot puts the original code back. A seed
        without the option gets the original, in case another seed was played since the last reboot."""
        percent = (ctx.slot_data or {}).get("exp_multiplier", 100)
        current = (await bizhawk.read(ctx.bizhawk_ctx, [(ram.EXP_GAIN_CODE, 4, ram.FCRAM)]))[0]
        if not needs_patch(current, percent):
            return
        if await bizhawk.guarded_write(ctx.bizhawk_ctx, [(ram.EXP_GAIN_CODE, exp_word(percent), ram.FCRAM)],
                                       [(ram.EXP_GAIN_CODE, current, ram.FCRAM)]):
            logger.info(f"Experience: x{percent / 100:g}.")

    async def send_to_tracker(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """Store the current map and chapter in the server's data storage when they change, for the PopTracker pack."""
        values = {"map": snapshot.map_code.rstrip(b"\0").decode("ascii", "replace"),
                  "chapter": chapter_of(snapshot.story_step)}
        if (ctx.slot_data or {}).get("progressive_chapters"):
            values["chapter"] = reachable_chapter(values["chapter"], chapter_items(ctx))
        keys = tracker_keys(ctx.team, ctx.slot)
        for name, value in values.items():
            if self.sent_to_tracker.get(keys[name]) != value:
                await ctx.send_msgs([{"cmd": "Set", "key": keys[name], "default": value, "want_reply": False,
                                      "operations": [{"operation": "replace", "value": value}]}])
                self.sent_to_tracker[keys[name]] = value

    async def take_back_original_items(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """A chest of this seed still gives its original item: remove it once the game has added it. Chests opened
        while the client was away keep their item (nothing tells them apart from the player's own items)."""
        previous = self.previous
        if previous is None or previous.map_code != snapshot.map_code:
            self.pending = []
            return snapshot
        watched = [location_id - CHEST_ID_BASE for location_id in ctx.server_locations
                   if location_id - CHEST_ID_BASE in self.data.contents]
        self.pending += newly_opened(previous.chests, snapshot.chests, watched)
        inventory = bytearray(snapshot.inventory)
        points = dict(snapshot.points)
        taken: dict[int, Contents] = {}
        for number in self.pending:
            contents = next((given for given in self.data.contents[number]
                             if given_amount(given, previous, snapshot) >= given.quantity), None)
            if contents is None:
                continue  # not given yet (the item comes when the message closes)
            if contents.points:
                points[contents.points] -= contents.quantity
            else:
                inventory[contents.item] -= contents.quantity
            taken[number] = contents
        if not taken:
            return snapshot
        writes, guards = [], [(ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM)]
        addresses = points_addresses()
        for kind, total in points.items():
            if total != snapshot.points[kind]:
                writes.append((addresses[kind], total.to_bytes(4, "little"), ram.FCRAM))
                guards.append((addresses[kind], snapshot.points[kind].to_bytes(4, "little"), ram.FCRAM))
        for slot in {contents.item for contents in taken.values() if not contents.points}:
            writes.append((ram.INVENTORY + slot, [inventory[slot]], ram.FCRAM))
            guards.append((ram.INVENTORY + slot, [snapshot.inventory[slot]], ram.FCRAM))
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot
        self.pending = [number for number in self.pending if number not in taken]
        return snapshot._replace(inventory=bytes(inventory), points=points)

    async def take_back_gifts(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        gifts = [gift for location_id, gift in SHUFFLED_GIFTS.items() if location_id in ctx.server_locations]
        floors, writes = gift_take_backs(self.gift_floors, snapshot, gifts)
        if writes and not await bizhawk.guarded_write(
                ctx.bizhawk_ctx,
                [(ram.INVENTORY + slot, [quantity], ram.FCRAM) for slot, quantity in writes.items()],
                [(ram.INVENTORY + slot, [snapshot.inventory[slot]], ram.FCRAM) for slot in writes]
                + [(ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM)]):
            return snapshot  # the floors are kept: the next pass tries again
        self.gift_floors = floors
        inventory = bytearray(snapshot.inventory)
        for slot, quantity in writes.items():
            inventory[slot] = quantity
        return snapshot._replace(inventory=bytes(inventory))

    async def check_shops(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Send the check of a good bought since the last pass in this room, and take one copy back. A purchase is the
        good added to the bag while Prestige Points are spent; one made with the client closed does not count."""
        before = self.previous
        if before is None or before.map_code != snapshot.map_code:
            return snapshot
        spent = before.points["Prestige Points"] - snapshot.points["Prestige Points"]
        room = snapshot.map_code.rstrip(b"\0").decode("ascii", "replace")
        done = ctx.checked_locations | ctx.locations_checked
        inventory = bytearray(snapshot.inventory)
        for location_id in sorted(ctx.server_locations - done):
            good = self.data.goods.get(location_id)
            if good is None or good.map != room:
                continue
            item = good.item
            if not bought(good.price, spent, inventory[item] - before.inventory[item]):
                continue
            slot = ram.INVENTORY + item
            if not await bizhawk.guarded_write(ctx.bizhawk_ctx, [(slot, [inventory[item] - 1], ram.FCRAM)],
                                               [(slot, [inventory[item]], ram.FCRAM),
                                                (ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM)]):
                continue
            inventory[item] -= 1
            spent -= good.price  # one purchase pays for one check
            ctx.locations_checked.add(location_id)
            await ctx.check_locations({location_id})
            await self.tell_found_items(ctx, {location_id})
        return snapshot._replace(inventory=bytes(inventory))

    async def give_items(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Add every item received since the last time and store how many were given in the save."""
        received = [network_item.item for network_item in ctx.items_received]
        if snapshot.counter >= len(received):
            return snapshot
        quantities, points = received_writes(snapshot, received)
        writes = [(ram.INVENTORY + slot, [quantity], ram.FCRAM) for slot, quantity in quantities.items()]
        guards = [(ram.INVENTORY + slot, [snapshot.inventory[slot]], ram.FCRAM) for slot in quantities]
        addresses = points_addresses()
        for kind, total in points.items():
            writes.append((addresses[kind], total.to_bytes(4, "little"), ram.FCRAM))
            guards.append((addresses[kind], snapshot.points[kind].to_bytes(4, "little"), ram.FCRAM))
        writes.append((ram.RECEIVED_ITEMS_COUNTER, len(received).to_bytes(2, "little"), ram.FCRAM))
        guards += [(ram.RECEIVED_ITEMS_COUNTER, snapshot.counter.to_bytes(2, "little"), ram.FCRAM),
                   (ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM)]
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot
        for ap_id in received[snapshot.counter:]:
            await bizhawk.display_message(ctx.bizhawk_ctx, f"Received {ITEM_NAMES.get(ap_id, ap_id)}")
        inventory = bytearray(snapshot.inventory)
        for slot, quantity in quantities.items():
            if slot in self.gift_floors:  # received before the story gives it: not the gift
                self.gift_floors[slot] += quantity - snapshot.inventory[slot]
            inventory[slot] = quantity
        return snapshot._replace(inventory=bytes(inventory), points={**snapshot.points, **points},
                                 counter=len(received))

    async def enforce_keys(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        received = [network_item.item for network_item in ctx.items_received]
        quantities = key_quantities(snapshot.inventory, received[:snapshot.counter])
        if not quantities:
            return snapshot
        writes = [(ram.INVENTORY + slot, [quantity], ram.FCRAM) for slot, quantity in quantities.items()]
        guards = [(ram.INVENTORY + slot, [snapshot.inventory[slot]], ram.FCRAM) for slot in quantities]
        guards.append((ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM))
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot
        inventory = bytearray(snapshot.inventory)
        for slot, quantity in quantities.items():
            inventory[slot] = quantity
        return snapshot._replace(inventory=bytes(inventory))

    async def hold_chapters(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Option progressive_chapters (chapters.py): hold the story at the start of a chapter, release it once its
        item is received. Never while a scene runs."""
        change = step_to_write(snapshot.story_step, chapter_items(ctx), (ctx.slot_data or {}).get("goal_chapter", 0))
        if change is None:
            return snapshot
        story_step, chapter, locked = change
        idle = bytes(4)
        guards = [(ram.CURRENT_MAP, snapshot.map_code, ram.FCRAM),
                  (ram.STORY_STEP, snapshot.story_step.to_bytes(4, "little"), ram.FCRAM),
                  (ram.SCENE_BUSY, idle, ram.FCRAM), (ram.SCENE_STEP, idle, ram.FCRAM)]
        writes = [(ram.STORY_STEP, story_step.to_bytes(4, "little"), ram.FCRAM)]
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot  # a scene is running: try again at the next pass
        if locked:
            shown, logged = (f"Chapter {chapter} locked: find the item",
                             f"Chapter {chapter} waits for a Progressive Chapter item.")
        else:
            shown, logged = open_messages(chapter, snapshot.map_code.rstrip(b"\0").decode("ascii", "replace"))
        logger.info(logged)
        await bizhawk.display_message(ctx.bizhawk_ctx, shown)
        return snapshot._replace(story_step=story_step)
