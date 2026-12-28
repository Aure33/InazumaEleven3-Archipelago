from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase, TestCase
from unittest.mock import AsyncMock, patch

from worlds.LauncherComponents import components

from .. import ram
from ..chapters import NEXT_SCENES, QUIET_STEPS, items_needed, open_messages, reachable_chapter, step_to_write
from ..client import (DOOR_KEY_IDS, SHUFFLED_GIFTS, STORY_STEPS, InazumaEleven3Client, Snapshot, bought,
                      chest_opened, done_locations, gift_take_backs, goal_reached, in_game, key_quantities, newly_opened, received_writes, release_of,
                      tracker_keys, chapter_of)
from ..experience import EXP_WORDS, exp_word, needs_patch
from ..items import ITEM_NAME_TO_ID, PROGRESSIVE_CHAPTER
from ..location_data import STORY_MATCHES
from ..locations import CHAPTER_ID_BASE, CHEST_ID_BASE, LOCATION_NAME_TO_ID
from ..options import ExpMultiplier
from ..releases import OTHERS, TEAM_OGRE_ATTACKS


def snapshot(step: int = 10040, chests: bytes = bytes(128), inventory: bytes = bytes(1024), counter: int = 0,
             prestige: int = 100, friendship: int = 10) -> Snapshot:
    return Snapshot(b"mr88b41\0", step, chests, inventory,
                    {"Prestige Points": prestige, "Friendship Points": friendship}, counter)


class TestClient(TestCase):
    def test_release_from_the_code(self) -> None:
        version = bytes.fromhex("0500a0e3")
        self.assertEqual("Team Ogre Attacks!", release_of(ram.CODE_SIGNATURE, version))
        self.assertEqual("Bomb Blast", release_of(ram.CODE_SIGNATURE, bytes.fromhex("0400a0e3")))
        self.assertIsNone(release_of(bytes(8), version))
        self.assertIsNone(release_of(ram.CODE_SIGNATURE, bytes.fromhex("0600a0e3")))

    def test_goal(self) -> None:
        chapter = {"goal": 0, "goal_chapter": 10, "goal_story_step": 110000}
        self.assertFalse(goal_reached(snapshot(109900), chapter))
        self.assertTrue(goal_reached(snapshot(110000), chapter))
        self.assertTrue(goal_reached(snapshot(110000), {"goal_story_step": 110000}))  # a seed made before the option
        self.assertFalse(goal_reached(snapshot(110000), None))
        ogre = chapter | {"goal": 1}
        self.assertFalse(goal_reached(snapshot(110200)._replace(after_story=15), ogre))
        self.assertTrue(goal_reached(snapshot(110200)._replace(after_story=31), ogre))

    def test_goal_missing_from_the_other_releases(self) -> None:
        client = InazumaEleven3Client()
        client.release = "Bomb Blast"
        ctx = SimpleNamespace(slot_data={"goal": 1})
        with self.assertLogs("Client", "WARNING"):
            client.warn_of_goal(ctx)
        with self.assertNoLogs("Client", "WARNING"):  # said once
            client.warn_of_goal(ctx)
            client.goal_warned, client.release = False, "Team Ogre Attacks!"
            client.warn_of_goal(ctx)

    def test_tracker_values(self) -> None:
        self.assertEqual(1, chapter_of(10040))
        self.assertEqual(5, chapter_of(53000))
        self.assertEqual(10, chapter_of(110000))  # after the end of the story: still the last chapter
        keys = tracker_keys(0, 2)
        self.assertEqual("inazuma_eleven_3_map_0_2", keys["map"])
        self.assertEqual("inazuma_eleven_3_chapter_0_2", keys["chapter"])

    def test_exp_multiplier_words(self) -> None:
        self.assertEqual(set(ExpMultiplier.name_lookup), set(EXP_WORDS))
        self.assertEqual(bytes.fromhex("0240a0e1"), exp_word(100))  # the game's own instruction
        self.assertTrue(needs_patch(exp_word(100), 200))
        self.assertTrue(needs_patch(exp_word(200), 100))  # a seed without the option after one with it
        self.assertFalse(needs_patch(exp_word(200), 200))
        self.assertFalse(needs_patch(bytes(4), 200))  # unknown code is left alone

    def test_chapter_held_and_released(self) -> None:
        self.assertEqual(list(range(10)), [items_needed(chapter) for chapter in range(1, 11)])
        self.assertEqual((20149, 2, True), step_to_write(20150, 0, 10))
        self.assertIsNone(step_to_write(20150, 1, 10))
        self.assertIsNone(step_to_write(20149, 0, 10))  # held already
        self.assertEqual((20150, 2, False), step_to_write(20149, 1, 10))
        self.assertEqual((30199, 3, True), step_to_write(30200, 1, 10))
        self.assertEqual((30200, 3, False), step_to_write(30199, 2, 10))
        self.assertEqual((40199, 4, True), step_to_write(40200, 2, 10))
        self.assertEqual((40200, 4, False), step_to_write(40199, 3, 10))
        self.assertEqual((50199, 5, True), step_to_write(50200, 3, 10))
        self.assertEqual((50200, 5, False), step_to_write(50199, 4, 10))
        self.assertEqual((60199, 6, True), step_to_write(60200, 4, 10))
        self.assertEqual((60200, 6, False), step_to_write(60199, 5, 10))
        self.assertEqual((70199, 7, True), step_to_write(70200, 5, 10))
        self.assertEqual((70200, 7, False), step_to_write(70199, 6, 10))
        self.assertEqual((80199, 8, True), step_to_write(80200, 6, 10))
        self.assertEqual((80200, 8, False), step_to_write(80199, 7, 10))
        self.assertEqual((90199, 9, True), step_to_write(90200, 7, 10))
        self.assertEqual((90200, 9, False), step_to_write(90199, 8, 10))
        self.assertEqual((100199, 10, True), step_to_write(100200, 8, 10))
        self.assertEqual((100200, 10, False), step_to_write(100199, 9, 10))
        self.assertIsNone(step_to_write(30200, 0, 2))  # past the goal chapter: nothing is locked
        self.assertIsNone(step_to_write(20200, 0, 10))  # the scene has been played: too late to hold

    def test_an_open_chapter_says_where_to_go(self) -> None:
        self.assertEqual(QUIET_STEPS.keys(), NEXT_SCENES.keys())
        for chapter, scene in NEXT_SCENES.items():
            for room in (scene.map, "mr02b01"):
                shown, logged = open_messages(chapter, room)
                self.assertLessEqual(len(shown), 45)  # BizHawk cuts what is wider than its window
                self.assertIn(scene.action, logged)
                self.assertEqual(scene.on_arrival and room == scene.map, "come back" in shown)
                self.assertEqual("come back" in shown, "come back" in logged)
        self.assertEqual("Chapter 2 open: Raimon dormitory", open_messages(2, "mr07b04")[0])

    def test_chapter_shown_to_the_tracker(self) -> None:
        self.assertEqual(1, reachable_chapter(2, 0))
        self.assertEqual(2, reachable_chapter(3, 1))
        self.assertEqual(3, reachable_chapter(7, 2))
        self.assertEqual(4, reachable_chapter(7, 3))
        self.assertEqual(5, reachable_chapter(7, 4))
        self.assertEqual(6, reachable_chapter(7, 5))
        self.assertEqual(7, reachable_chapter(7, 6))
        self.assertEqual(7, reachable_chapter(8, 6))
        self.assertEqual(8, reachable_chapter(8, 7))
        self.assertEqual(8, reachable_chapter(9, 7))
        self.assertEqual(9, reachable_chapter(9, 8))
        self.assertEqual(9, reachable_chapter(10, 8))
        self.assertEqual(10, reachable_chapter(10, 9))
        for chapter, step in QUIET_STEPS.items():
            self.assertEqual(chapter, step // 10_000)

    def test_chapter_item_is_not_put_in_the_bag(self) -> None:
        quantities, points = received_writes(snapshot(), [ITEM_NAME_TO_ID[PROGRESSIVE_CHAPTER]])
        self.assertEqual(({}, {}), (quantities, points))

    def test_launcher_opens_the_patch(self) -> None:
        client = next(component for component in components if component.display_name == "BizHawk Client")
        self.assertIn(".apie3", client.file_identifier.suffixes)

    def test_gift_taken_back(self) -> None:
        boots = next(gift for gift in SHUFFLED_GIFTS.values() if gift.name == "White boots Gift")
        item = boots.items[0]
        bag = bytearray(1024)
        floors, writes = gift_take_backs({}, snapshot(step=boots.story_step - 100, inventory=bytes(bag)), [boots])
        self.assertEqual(({item: 0}, {}), (floors, writes))
        bag[item] = 1  # the scene gives it
        self.assertEqual(({}, {item: 0}),
                         gift_take_backs(floors, snapshot(step=boots.story_step, inventory=bytes(bag)), [boots]))
        # received from the multiworld before the scene (the floor is raised): only the scene's copy goes
        bag[item] = 2
        self.assertEqual(({}, {item: 1}),
                         gift_take_backs({item: 1}, snapshot(step=boots.story_step, inventory=bytes(bag)), [boots]))
        # the client was not there before the scene: nothing is taken
        self.assertEqual(({}, {}),
                         gift_take_backs({}, snapshot(step=boots.story_step, inventory=bytes(bag)), [boots]))

    def test_gift_with_a_choice(self) -> None:
        pendant = next(gift for gift in SHUFFLED_GIFTS.values() if gift.name == "Pendant Gift")
        kept, chosen, other = pendant.items
        bag = bytearray(1024)
        floors, _ = gift_take_backs({}, snapshot(step=pendant.story_step - 100, inventory=bytes(bag)), [pendant])
        floors[kept] += 1  # received from the multiworld before the choice
        bag[kept], bag[chosen] = 1, 1
        floors, writes = gift_take_backs(floors, snapshot(step=pendant.story_step, inventory=bytes(bag)), [pendant])
        self.assertEqual(({}, {chosen: 0}), (floors, writes))
        self.assertNotIn(other, writes)

    def test_gift_locations_follow_the_story(self) -> None:
        for location_id, gift in SHUFFLED_GIFTS.items():
            self.assertEqual(gift.story_step, STORY_STEPS[location_id])

    def test_shop_purchase(self) -> None:
        self.assertTrue(bought(10, 10, 1))
        self.assertTrue(bought(10, 30, 3))
        self.assertFalse(bought(10, 0, 1))  # given by a chest or the server
        self.assertFalse(bought(10, 10, 0))  # something else was bought
        self.assertFalse(any(good.item in DOOR_KEY_IDS for data in (TEAM_OGRE_ATTACKS, OTHERS) for good in data.goods.values()))

    def test_in_game(self) -> None:
        self.assertTrue(in_game(b"mr88b41\0"))
        self.assertFalse(in_game(bytes(8)))

    def test_chest_bits(self) -> None:
        chests = bytearray(128)
        chests[0] = 0x02
        self.assertTrue(chest_opened(bytes(chests), 1))
        self.assertFalse(chest_opened(bytes(chests), 0))
        self.assertEqual([1], newly_opened(bytes(128), bytes(chests), [0, 1, 2]))

    def test_done_locations(self) -> None:
        match = STORY_MATCHES[0]
        match_id = LOCATION_NAME_TO_ID[match.name]
        chest_number = next(iter(TEAM_OGRE_ATTACKS.contents))
        chests = bytearray(128)
        chests[chest_number // 8] |= 1 << (chest_number % 8)
        ids = {match_id, CHEST_ID_BASE + chest_number, CHAPTER_ID_BASE + 1}
        self.assertEqual(set(), done_locations(snapshot(step=match.story_step - 1), ids))
        self.assertEqual({match_id}, done_locations(snapshot(step=match.story_step), ids))
        self.assertEqual({match_id, CHEST_ID_BASE + chest_number, CHAPTER_ID_BASE + 1},
                         done_locations(snapshot(step=20000, chests=bytes(chests)), ids))
        self.assertEqual(20000, STORY_STEPS[CHAPTER_ID_BASE + 1])

    def test_received_writes(self) -> None:
        water = ITEM_NAME_TO_ID["Mineral water"]
        points = ITEM_NAME_TO_ID[next(name for name in ITEM_NAME_TO_ID if name.endswith("Prestige Points"))]
        inventory = bytearray(1024)
        inventory[water] = 98
        quantities, totals = received_writes(snapshot(inventory=bytes(inventory), counter=1), [water, water, water, points])
        self.assertEqual({water: 99}, quantities)  # capped
        self.assertGreater(totals["Prestige Points"], 100)

    def test_door_keys_follow_the_received_ones(self) -> None:
        key = min(DOOR_KEY_IDS)
        inventory = bytearray(1024)
        inventory[key] = 1  # bought in a shop, never received
        self.assertEqual({key: 0}, key_quantities(bytes(inventory), []))
        self.assertEqual({}, key_quantities(bytes(inventory), [key]))


class TestShopList(IsolatedAsyncioTestCase):
    """The goods still to buy are listed once per visit, one line at a time on the screen."""

    def setUp(self) -> None:
        self.room = next(good.map for good in TEAM_OGRE_ATTACKS.goods.values())
        self.goods = {location: good for location, good in TEAM_OGRE_ATTACKS.goods.items() if good.map == self.room}
        self.client = InazumaEleven3Client()
        self.ctx = SimpleNamespace(
            bizhawk_ctx=None, slot=1, player_names={1: "Mark", 2: "Axel"}, checked_locations=set(),
            locations_checked=set(), server_locations=set(TEAM_OGRE_ATTACKS.goods),
            locations_info={location: SimpleNamespace(item=7, player=2 if number % 2 else 1)
                            for number, location in enumerate(sorted(TEAM_OGRE_ATTACKS.goods))},
            item_names=SimpleNamespace(lookup_in_slot=lambda item, player: "Lamp"))

    async def visit(self, room: str, passes: int, seconds: float = 1.0) -> list[str]:
        shown = AsyncMock()
        with patch("worlds._bizhawk.display_message", shown), patch("worlds.inazuma_eleven_3.client.time") as clock:
            for _ in range(passes):
                self.now = getattr(self, "now", 100.0) + seconds
                clock.monotonic.return_value = self.now
                await self.client.tell_shop(self.ctx, snapshot()._replace(map_code=room.encode() + b"\0"))
        return [call.args[1] for call in shown.await_args_list]

    async def test_each_good_once_cheapest_first(self) -> None:
        lines = await self.visit(self.room, 40)
        self.assertEqual(len(self.goods), len(lines))
        first = min(self.goods.values(), key=lambda good: (good.price, good.name))
        self.assertTrue(lines[0].startswith(f"Buy {first.name}: Lamp"))
        self.assertTrue(any(line.endswith("(Axel)") for line in lines))
        self.assertFalse(any("Mark" in line for line in lines))
        self.assertEqual([], await self.visit(self.room, 5))

    async def test_lines_are_spaced_and_stop_at_the_door(self) -> None:
        self.assertEqual(2, len(await self.visit(self.room, 4, 0.5)))
        self.assertEqual([], await self.visit("mr02b01", 5))
        self.assertEqual(len(self.goods), len(await self.visit(self.room, 40)))  # back in the shop: the list again

    async def test_goods_already_bought_are_left_out(self) -> None:
        self.ctx.checked_locations = set(self.goods)
        self.assertEqual([], await self.visit(self.room, 5))
